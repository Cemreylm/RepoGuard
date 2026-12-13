from unittest.mock import patch
from urllib.error import HTTPError

from repoguard.github_api import analyze_github_repository


METADATA = {
    "full_name": "test/RepoGuard",
    "description": "Test repository",
    "language": "Python",
    "stargazers_count": 10,
    "forks_count": 3,
    "open_issues_count": 0,
    "created_at": "2026-01-01",
    "updated_at": "2026-01-02",
    "default_branch": "main",
    "archived": False
}


def make_tree(paths, truncated=False):
    return {
        "truncated": truncated,
        "tree": [
            {"path": path, "type": kind}
            for path, kind in paths
        ]
    }


@patch("repoguard.github_api.get_github_data")
def test_complete_github_repository(mock_api):
    mock_api.side_effect = [
        METADATA,
        make_tree([
            ("README.md", "blob"),
            ("LICENSE", "blob"),
            (".gitignore", "blob"),
            ("tests", "tree"),
            (".github/workflows/tests.yml", "blob")
        ])
    ]

    result = analyze_github_repository("test", "RepoGuard")

    assert result["score"] == 100
    assert result["recommendations"] == []


@patch("repoguard.github_api.get_github_data")
def test_incomplete_github_repository(mock_api):
    mock_api.side_effect = [
        METADATA,
        make_tree([
            ("README.md", "blob")
        ])
    ]

    result = analyze_github_repository("test", "RepoGuard")

    assert result["score"] == 25
    assert len(result["recommendations"]) == 4


@patch("repoguard.github_api.get_github_data")
def test_repository_not_found(mock_api):
    mock_api.side_effect = HTTPError(
        "https://api.github.com",
        404,
        "Not Found",
        None,
        None
    )

    assert analyze_github_repository("test", "missing") is None


@patch("repoguard.github_api.get_github_data")
def test_complete_community_score(mock_api):
    mock_api.side_effect = [
        METADATA,
        make_tree([
            ("SECURITY.md", "blob"),
            ("CONTRIBUTING.md", "blob"),
            ("CODE_OF_CONDUCT.md", "blob"),
            ("CHANGELOG.md", "blob")
        ])
    ]

    result = analyze_github_repository("test", "RepoGuard")

    assert result["community_score"] == 100
    assert all(result["community_checks"].values())
    assert result["community_recommendations"] == []


@patch("repoguard.github_api.get_github_data")
def test_partial_community_score(mock_api):
    mock_api.side_effect = [
        METADATA,
        make_tree([
            ("SECURITY.md", "blob"),
            ("CONTRIBUTING.md", "blob")
        ])
    ]

    result = analyze_github_repository("test", "RepoGuard")

    assert result["community_score"] == 50
    assert len(result["community_recommendations"]) == 2


@patch("repoguard.github_api.get_github_data")
def test_empty_community_score(mock_api):
    mock_api.side_effect = [
        METADATA,
        make_tree([
            ("README.md", "blob")
        ])
    ]

    result = analyze_github_repository("test", "RepoGuard")

    assert result["community_score"] == 0
    assert not any(result["community_checks"].values())
    assert len(result["community_recommendations"]) == 4


@patch("repoguard.github_api.get_github_data")
def test_nested_tests(mock_api):
    mock_api.side_effect = [
        METADATA,
        make_tree([
            ("src/backend/tests", "tree"),
            ("src/backend/tests/test_app.py", "blob")
        ])
    ]

    result = analyze_github_repository("test", "RepoGuard")

    assert result["checks"]["tests folder"] is True


@patch("repoguard.github_api.get_github_data")
def test_nested_community_documents(mock_api):
    mock_api.side_effect = [
        METADATA,
        make_tree([
            (".github/SECURITY.md", "blob"),
            ("docs/CONTRIBUTING.md", "blob"),
            (".github/CODE_OF_CONDUCT.md", "blob"),
            ("CHANGELOG.md", "blob")
        ])
    ]

    result = analyze_github_repository("test", "RepoGuard")

    assert result["community_score"] == 100


@patch("repoguard.github_api.get_github_data")
def test_github_actions_detection(mock_api):
    mock_api.side_effect = [
        METADATA,
        make_tree([
            (".github/workflows/ci.yml", "blob")
        ])
    ]

    result = analyze_github_repository("test", "RepoGuard")

    assert result["has_ci"] is True


@patch("repoguard.github_api.get_github_data")
def test_repository_statistics(mock_api):
    mock_api.side_effect = [
        METADATA,
        make_tree([])
    ]

    result = analyze_github_repository("test", "RepoGuard")

    assert result["stars"] == 10
    assert result["forks"] == 3
    assert result["language"] == "Python"
    assert result["default_branch"] == "main"


@patch("repoguard.github_api.get_github_data")
def test_truncated_tree(mock_api):
    mock_api.side_effect = [
        METADATA,
        make_tree([], truncated=True)
    ]

    result = analyze_github_repository("test", "RepoGuard")

    assert result["scan_complete"] is False
    assert any(
        "truncated" in message
        for message in result["recommendations"]
    )


@patch("repoguard.github_api.get_github_data")
def test_archived_repository(mock_api):
    mock_api.side_effect = [
        {**METADATA, "archived": True},
        make_tree([])
    ]

    result = analyze_github_repository("test", "RepoGuard")

    assert result["archived"] is True
    assert result["activity"] == "Archived"
