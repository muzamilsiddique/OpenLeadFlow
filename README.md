# OpenLeadFlow

OpenLeadFlow is a lightweight, self-hostable lead management API built with Python and FastAPI. It provides a simple foundation for capturing leads, tracking their status, and recording qualification details before connecting a CRM or automation platform.

> **Project status:** Early-stage MVP. The current release is a backend API with SQLite storage. It does not yet include an AI model, external CRM integrations, authentication, or a web dashboard.

## Features

- Create, retrieve, update, and delete leads
- Filter leads by pipeline status
- Record contact details, source, notes, and qualification score
- SQLite persistence
- Request validation with Pydantic
- Interactive Swagger API docs
- Automated tests with pytest

## Requirements

- Python 3.10+
- pip

## Quick start

```bash
git clone https://github.com/muzamilsiddique/OpenLeadFlow.git
cd OpenLeadFlow

python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open:
- API: http://127.0.0.1:8000
- Interactive docs: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

The SQLite database is created automatically at `openleadflow.db` in the project directory.

## API examples

Create a lead:

```bash
curl -X POST http://127.0.0.1:8000/leads \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Ayesha Khan",
    "email": "ayesha@example.com",
    "company": "Example Studio",
    "source": "website",
    "notes": "Interested in workflow automation"
  }'
```

List leads:

```bash
curl http://127.0.0.1:8000/leads
```

Filter by status:

```bash
curl "http://127.0.0.1:8000/leads?status=new"
```

## Lead lifecycle

Supported statuses:

`new` → `contacted` → `qualified` → `proposal` → `won` / `lost`

The API validates status values but does not enforce a particular transition order yet.

## Run tests

```bash
pytest
```

## Project structure

```text
OpenLeadFlow/
├── app/
│   ├── __init__.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
├── tests/
│   └── test_api.py
├── .gitignore
├── CONTRIBUTING.md
├── LICENSE
└── requirements.txt
```

## Roadmap

- [ ] Add authentication and API keys
- [ ] Add pagination and sorting
- [ ] Add webhook notifications
- [ ] Add configurable lead qualification rules
- [ ] Add CRM integration examples
- [ ] Add a small web dashboard
- [ ] Evaluate optional AI-assisted lead summaries

Roadmap items are plans, not implemented features.

## Contributing

Contributions, bug reports, and suggestions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## License

Released under the MIT License. See [LICENSE](LICENSE).
