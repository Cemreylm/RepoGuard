
from pathlib import Path


def analyze_repository(repo_path):
    """
    Checks the basic health of a local repository.
    """

    repo = Path(repo_path)

    checks = {
        "README.md": (repo / "README.md").exists(),
        "LICENSE": (repo / "LICENSE").exists(),
        ".gitignore": (repo / ".gitignore").exists(),
        "tests folder": (repo / "tests").is_dir(),
    }

    passed = 0

    print("\n===== REPOGUARD ANALYSIS =====\n")

    for name, result in checks.items():
        if result:
            print(f"[OK] {name}")
            passed += 1
        else:
            print(f"[MISSING] {name}")

    score = int((passed / len(checks)) * 100)

    print("\n------------------------------")
    print(f"Repository Health Score: {score}/100")
    print("------------------------------")

    return {
        "score": score,
        "checks": checks
    }
