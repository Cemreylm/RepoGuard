
from unittest.mock import patch
from urllib.error import HTTPError

from repoguard.github_api import analyze_github_repository


METADATA = {
    "full_name": "test/RepoGuard",
    "description": "Test repository",
    "language": "Python",
    "stargazers_count": 0,
    "forks_count": 0,
    "open_issues_count": 0,
    "created_at": "2026-01-01",
    "updated_at": "2026-01-02",
    "archived": False
}


@patch("repoguard.github_api.get_github_data")
def test_complete_github_repository(mock_api):
    mock_api.side_effect = [
        METADATA,
        [
            {"name": "README.md", "type": "file"},
            {"name": "LICENSE", "type": "file"},
            {"name": ".gitignore", "type": "file"},
            {"name": "tests", "type": "dir"}
        ]
    ]

    result = analyze_github_repository("test", "RepoGuard")

    assert result["score"] == 100
    assert result["recommendations"] == []


@patch("repoguard.github_api.get_github_data")
def test_incomplete_github_repository(mock_api):
    mock_api.side_effect = [
        METADATA,
        [
            {"name": "README.md", "type": "file"}
        ]
    ]

    result = analyze_github_repository("test", "RepoGuard")

    assert result["score"] == 25
    assert len(result["recommendations"]) == 3


@patch("repoguard.github_api.get_github_data")
def test_repository_not_found(mock_api):
    mock_api.side_effect = HTTPError(
        "https://api.github.com",
        404,
        "Not Found",
        None,
        None
    )

    result = analyze_github_repository("test", "missing")

    assert result is None
