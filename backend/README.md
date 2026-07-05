# Backend

This backend provides a minimal FastAPI scaffold for the PM MVP.

## Run locally

Use uv to install dependencies and start the server:

```bash
uv sync
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Tests

```bash
uv run pytest
```
