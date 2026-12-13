
from main import parse_github_url


def test_valid_url():
    assert parse_github_url(
        "https://github.com/Cemreylm/RepoGuard"
    ) == ("Cemreylm", "RepoGuard")


def test_git_extension():
    assert parse_github_url(
        "https://github.com/Cemreylm/RepoGuard.git"
    ) == ("Cemreylm", "RepoGuard")


def test_invalid_website():
    assert parse_github_url(
        "https://google.com"
    ) is None


def test_missing_repository():
    assert parse_github_url(
        "https://github.com/Cemreylm"
    ) is None


def test_empty_url():
    assert parse_github_url("") is None
