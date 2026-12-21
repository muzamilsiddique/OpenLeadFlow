# Contributing to OpenLeadFlow

Thanks for considering a contribution.

## Before you start

1. Check existing issues to avoid duplicate work.
2. For a significant change, open an issue to discuss the approach.
3. Keep pull requests focused and explain the reason for the change.

## Development setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Tests

Run `pytest` before opening a pull request.

## Pull requests

Please include:
- A clear summary of the change
- Steps to reproduce or test it
- Tests for bug fixes or new behavior where practical

By contributing, you agree that your contributions will be licensed under the project's MIT License.
