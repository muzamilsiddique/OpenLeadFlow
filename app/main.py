from datetime import datetime, timezone
from typing import Optional

from fastapi import Depends, FastAPI, HTTPException, Query, status
from sqlmodel import Session, select

from app.database import create_db_and_tables, get_session
from app.models import Lead, LeadStatus
from app.schemas import LeadCreate, LeadRead, LeadUpdate

app = FastAPI(
    title="OpenLeadFlow API",
    description="A lightweight open-source API for managing and qualifying leads.",
    version="0.1.0",
)


@app.on_event("startup")
def on_startup() -> None:
    create_db_and_tables()


@app.get("/health", tags=["system"])
def health_check():
    return {"status": "ok", "service": "OpenLeadFlow API", "version": "0.1.0"}


@app.post("/leads", response_model=LeadRead, status_code=status.HTTP_201_CREATED, tags=["leads"])
def create_lead(payload: LeadCreate, session: Session = Depends(get_session)):
    existing = session.exec(select(Lead).where(Lead.email == str(payload.email))).first()
    if existing:
        raise HTTPException(status_code=409, detail="A lead with this email already exists.")

    lead_data = payload.model_dump()
    lead_data["email"] = str(payload.email)
    lead = Lead(**lead_data)
    session.add(lead)
    session.commit()
    session.refresh(lead)
    return lead


@app.get("/leads", response_model=list[LeadRead], tags=["leads"])
def list_leads(
    status_filter: Optional[LeadStatus] = Query(default=None, alias="status"),
    limit: int = Query(default=50, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    session: Session = Depends(get_session),
):
    statement = select(Lead).order_by(Lead.created_at.desc()).offset(offset).limit(limit)
    if status_filter:
        statement = statement.where(Lead.status == status_filter)
    return session.exec(statement).all()


@app.get("/leads/{lead_id}", response_model=LeadRead, tags=["leads"])
def get_lead(lead_id: int, session: Session = Depends(get_session)):
    lead = session.get(Lead, lead_id)
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found.")
    return lead


@app.patch("/leads/{lead_id}", response_model=LeadRead, tags=["leads"])
def update_lead(lead_id: int, payload: LeadUpdate, session: Session = Depends(get_session)):
    lead = session.get(Lead, lead_id)
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found.")

    updates = payload.model_dump(exclude_unset=True)
    if "email" in updates and updates["email"] is not None:
        normalized_email = str(updates["email"])
        duplicate = session.exec(
            select(Lead).where(Lead.email == normalized_email, Lead.id != lead_id)
        ).first()
        if duplicate:
            raise HTTPException(status_code=409, detail="Another lead already uses this email.")
        updates["email"] = normalized_email

    for key, value in updates.items():
        setattr(lead, key, value)
    lead.updated_at = datetime.now(timezone.utc)
    session.add(lead)
    session.commit()
    session.refresh(lead)
    return lead


@app.delete("/leads/{lead_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["leads"])
def delete_lead(lead_id: int, session: Session = Depends(get_session)):
    lead = session.get(Lead, lead_id)
    if not lead:
        raise HTTPException(status_code=404, detail="Lead not found.")
    session.delete(lead)
    session.commit()
    return None
