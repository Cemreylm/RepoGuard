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


@patch("repoguard.github_api.get_github_data")
def test_complete_community_score(mock_api):
    mock_api.side_effect = [
        METADATA,
        [
            {"name": "SECURITY.md", "type": "file"},
            {"name": "CONTRIBUTING.md", "type": "file"},
            {"name": "CODE_OF_CONDUCT.md", "type": "file"},
            {"name": "CHANGELOG.md", "type": "file"}
        ]
    ]

    result = analyze_github_repository("test", "RepoGuard")

    assert result["community_score"] == 100
    assert all(result["community_checks"].values())
    assert result["community_recommendations"] == []


@patch("repoguard.github_api.get_github_data")
def test_partial_community_score(mock_api):
    mock_api.side_effect = [
        METADATA,
        [
            {"name": "SECURITY.md", "type": "file"},
            {"name": "CONTRIBUTING.md", "type": "file"}
        ]
    ]

    result = analyze_github_repository("test", "RepoGuard")

    assert result["community_score"] == 50
    assert result["community_checks"]["SECURITY.md"] is True
    assert result["community_checks"]["CONTRIBUTING.md"] is True
    assert result["community_checks"]["CODE_OF_CONDUCT.md"] is False
    assert result["community_checks"]["CHANGELOG.md"] is False
    assert len(result["community_recommendations"]) == 2


@patch("repoguard.github_api.get_github_data")
def test_empty_community_score(mock_api):
    mock_api.side_effect = [
        METADATA,
        [
            {"name": "README.md", "type": "file"}
        ]
    ]

    result = analyze_github_repository("test", "RepoGuard")

    assert result["community_score"] == 0
    assert not any(result["community_checks"].values())
    assert len(result["community_recommendations"]) == 4
