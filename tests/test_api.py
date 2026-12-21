from fastapi.testclient import TestClient
from sqlmodel import SQLModel, Session, create_engine
from sqlmodel.pool import StaticPool

from app.database import get_session
from app.main import app

test_engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)


def override_get_session():
    with Session(test_engine) as session:
        yield session


app.dependency_overrides[get_session] = override_get_session
client = TestClient(app)


def setup_function():
    SQLModel.metadata.drop_all(test_engine)
    SQLModel.metadata.create_all(test_engine)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_create_and_get_lead():
    response = client.post(
        "/leads",
        json={"name": "Ayesha Khan", "email": "ayesha@example.com"},
    )
    assert response.status_code == 201
    lead_id = response.json()["id"]

    fetched = client.get(f"/leads/{lead_id}")
    assert fetched.status_code == 200
    assert fetched.json()["name"] == "Ayesha Khan"


def test_duplicate_email_is_rejected():
    payload = {"name": "Ayesha Khan", "email": "ayesha@example.com"}
    assert client.post("/leads", json=payload).status_code == 201
    assert client.post("/leads", json=payload).status_code == 409


def test_update_status_and_filter():
    created = client.post(
        "/leads",
        json={"name": "Bilal Ahmed", "email": "bilal@example.com"},
    ).json()
    updated = client.patch(f"/leads/{created['id']}", json={"status": "qualified"})
    assert updated.status_code == 200
    assert updated.json()["status"] == "qualified"
    assert len(client.get("/leads?status=qualified").json()) == 1


def test_delete_lead():
    created = client.post(
        "/leads",
        json={"name": "Sara Ali", "email": "sara@example.com"},
    ).json()
    deleted = client.delete(f"/leads/{created['id']}")
    assert deleted.status_code == 204
    assert client.get(f"/leads/{created['id']}").status_code == 404
