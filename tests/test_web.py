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
    assert b'<span class="score-number">100</span>' in response.data
    assert b"OUT OF 100" in response.data


@patch("app.analyze_github_repository")
def test_community_score(mock_analysis):
    mock_analysis.return_value = {
        "repository": "Cemreylm/RepoGuard",
        "score": 100,
        "checks": {"README": True},
        "recommendations": [],
        "community_score": 50,
        "community_checks": {
            "SECURITY.md": True,
            "CONTRIBUTING.md": True,
            "CODE_OF_CONDUCT.md": False,
            "CHANGELOG.md": False
        },
        "community_recommendations": [
            "Add a community code of conduct.",
            "Add a changelog to track releases."
        ]
    }

    client = app.test_client()
    response = client.post(
        "/",
        data={"url": "https://github.com/Cemreylm/RepoGuard"}
    )

    assert response.status_code == 200
    assert b"Community Score" in response.data
    assert b'<span class="score-number">50</span>' in response.data
    assert b"SECURITY.md" in response.data
    assert b"CONTRIBUTING.md" in response.data
    assert b"CODE_OF_CONDUCT.md" in response.data
    assert b"CHANGELOG.md" in response.data
    assert b"Add a community code of conduct." in response.data
