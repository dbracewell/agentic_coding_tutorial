"""Frontend serving endpoint tests."""

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_root_serves_frontend_index() -> None:
    """Root endpoint should serve the frontend HTML page."""

    response = client.get("/")

    assert response.status_code == 200
    assert "<title>Sentiment App</title>" in response.text


def test_static_styles_are_served() -> None:
    """Static CSS should be reachable through FastAPI static mount."""

    response = client.get("/static/styles.css")

    assert response.status_code == 200
    assert "--accent-positive" in response.text


def test_static_javascript_is_served() -> None:
    """Static JS should be reachable through FastAPI static mount."""

    response = client.get("/static/app.js")

    assert response.status_code == 200
    assert "handleSubmit" in response.text
