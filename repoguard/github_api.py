
import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError


API_URL = "https://api.github.com"


def analyze_github_repository(owner, repo):
    """Analyze a public GitHub repository."""

    url = f"{API_URL}/repos/{owner}/{repo}"

    request = Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "RepoGuard"
        }
    )

    try:
        with urlopen(request, timeout=15) as response:
            metadata = json.loads(response.read().decode("utf-8"))

        contents_url = f"{url}/contents"

        contents_request = Request(
            contents_url,
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": "RepoGuard"
            }
        )

        with urlopen(contents_request, timeout=15) as response:
            contents = json.loads(response.read().decode("utf-8"))

        files = {
            item["name"].lower(): item["type"]
            for item in contents
        }

        checks = {
            "README": any(
                name.startswith("readme") and kind == "file"
                for name, kind in files.items()
            ),
            "LICENSE": any(
                name.startswith(("license", "copying"))
                for name in files
            ),
            ".gitignore": ".gitignore" in files,
            "tests folder": files.get("tests") == "dir"
        }

        passed = sum(checks.values())
        score = int((passed / len(checks)) * 100)

        print("\n===== REPOGUARD GITHUB ANALYSIS =====")
        print(f"Repository: {metadata['full_name']}")
        print(f"Stars: {metadata['stargazers_count']}")
        print(f"Forks: {metadata['forks_count']}")

        for name, result in checks.items():
            status = "[OK]" if result else "[MISSING]"
            print(f"{status} {name}")

        print("------------------------------------")
        print(f"Repository Health Score: {score}/100")

        return {
            "score": score,
            "checks": checks,
            "repository": metadata["full_name"]
        }

    except HTTPError as error:
        if error.code == 404:
            print("Repository not found or not public.")
        elif error.code == 403:
            print("GitHub API rate limit or access restriction.")
        else:
            print(f"GitHub API error: {error.code}")

    except URLError as error:
        print(f"Connection error: {error.reason}")

    except TimeoutError:
        print("GitHub connection timed out.")

    return None
