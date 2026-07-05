from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_root_returns_frontend_page() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert "Kanban Studio" in response.text


def test_health_returns_status() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_api_hello_returns_message() -> None:
    response = client.get("/api/hello")

    assert response.status_code == 200
    assert response.json() == {"message": "Hello from FastAPI"}


def test_dashboard_endpoint_returns_grouped_view() -> None:
    response = client.get("/api/dashboard")

    assert response.status_code == 200
    assert response.json() == {
        "count": 3,
        "sections": {
            "backlog": [
                {
                    "title": "Draft roadmap",
                    "weight": 2,
                    "summary": "Capture next steps.",
                },
                {
                    "title": "Plan launch check-in",
                    "weight": 1,
                    "summary": "Gather owners.",
                },
            ],
            "review": [
                {
                    "title": "Review onboarding copy",
                    "weight": 5,
                    "summary": "Check final messaging.",
                }
            ],
        },
    }
