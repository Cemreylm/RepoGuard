
from repoguard.analyzer import analyze_repository


def test_empty_repository_score(tmp_path):
    result = analyze_repository(tmp_path)
    assert result["score"] == 0


def test_complete_repository_score(tmp_path):
    (tmp_path / "README.md").write_text("# Test")
    (tmp_path / "LICENSE").write_text("MIT")
    (tmp_path / ".gitignore").write_text(".venv/")
    (tmp_path / "tests").mkdir()

    result = analyze_repository(tmp_path)
    assert result["score"] == 100


def test_partial_repository_score(tmp_path):
    (tmp_path / "README.md").write_text("# Test")
    (tmp_path / "tests").mkdir()

    result = analyze_repository(tmp_path)
    assert result["score"] == 50
