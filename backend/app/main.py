from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from starlette.responses import FileResponse, Response

app = FastAPI(title="Project Management MVP")

repo_root = Path(__file__).resolve().parent.parent.parent
frontend_out = repo_root / "frontend" / "out"
frontend_public = repo_root / "frontend" / "public"

if (frontend_out / "_next").exists():
    app.mount("/_next", StaticFiles(directory=frontend_out / "_next"), name="next_static")

if frontend_public.exists():
    app.mount("/public", StaticFiles(directory=frontend_public), name="public")


def build_dashboard_view(records: list[dict[str, object]]) -> dict[str, object]:
    grouped: dict[str, list[dict[str, object]]] = {}

    for record in records:
        bucket = str(record.get("state") or "unknown").strip().lower()
        entry = {
            "title": record["title"],
            "weight": int(record.get("weight", 0)),
            "summary": record.get("summary", ""),
        }
        grouped.setdefault(bucket, []).append(entry)

    return {
        "count": len(records),
        "sections": {
            key: sorted(value, key=lambda item: item["weight"], reverse=True)
            for key, value in grouped.items()
        },
    }


@app.get("/", response_class=HTMLResponse)
def read_root() -> Response:
    index_file = frontend_out / "index.html"
    if index_file.exists():
        return FileResponse(index_file)
    return Response(content="<html><body><h1>Hello world</h1></body></html>", media_type="text/html")


@app.get("/health")
def read_health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/hello")
def read_hello() -> dict[str, str]:
    return {"message": "Hello from FastAPI"}


@app.get("/api/dashboard")
def read_dashboard() -> dict[str, object]:
    records = [
        {
            "title": "Draft roadmap",
            "state": "Backlog",
            "weight": 2,
            "summary": "Capture next steps.",
        },
        {
            "title": "Review onboarding copy",
            "state": "Review",
            "weight": 5,
            "summary": "Check final messaging.",
        },
        {
            "title": "Plan launch check-in",
            "state": "Backlog",
            "weight": 1,
            "summary": "Gather owners.",
        },
    ]
    return build_dashboard_view(records)
