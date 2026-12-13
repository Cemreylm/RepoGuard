
from unittest.mock import patch
from app import app


def test_homepage():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"RepoGuard" in response.data


def test_invalid_url():
    client = app.test_client()
    response = client.post(
        "/", data={"url": "https://google.com"}
    )

    assert response.status_code == 200
    assert b"Invalid GitHub repository URL" in response.data


@patch("app.analyze_github_repository")
def test_valid_repository(mock_analysis):
    mock_analysis.return_value = {
        "repository": "Cemreylm/RepoGuard",
        "score": 100,
        "checks": {"README": True},
        "recommendations": []
    }

    client = app.test_client()
    response = client.post(
        "/",
        data={"url": "https://github.com/Cemreylm/RepoGuard"}
    )

    assert response.status_code == 200
    assert b"100/100" in response.data
