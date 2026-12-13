import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from datetime import datetime, timezone

API_URL = "https://api.github.com"


def get_github_data(url):
    request = Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "RepoGuard"
        }
    )

    with urlopen(request, timeout=15) as response:
        return json.loads(response.read().decode("utf-8"))


def analyze_github_repository(owner, repo):
    url = f"{API_URL}/repos/{owner}/{repo}"

    try:
        metadata = get_github_data(url)
        branch = quote(
            metadata.get("default_branch", "main"),
            safe=""
        )

        tree_data = get_github_data(
            f"{url}/git/trees/{branch}?recursive=1"
        )

        scan_complete = not tree_data.get("truncated", False)

        files = {
            item["path"].lower(): item["type"]
            for item in tree_data.get("tree", [])
        }

        def document_exists(filename):
            return any(
                files.get(path) == "blob"
                for path in [
                    filename,
                    f".github/{filename}",
                    f"docs/{filename}"
                ]
            )

        has_tests = any(
            (
                kind == "tree"
                and path.split("/")[-1] in {
                    "test", "tests", "__tests__"
                }
            )
            or (
                kind == "blob"
                and (
                    path.split("/")[-1].startswith("test_")
                    or path.endswith((
                        "_test.py",
                        "_test.go",
                        "_test.rs",
                        ".test.js",
                        ".test.ts",
                        ".test.tsx",
                        ".spec.js",
                        ".spec.ts"
                    ))
                )
            )
            for path, kind in files.items()
        )

        has_ci = any(
            path.startswith(".github/workflows/")
            and path.endswith((".yml", ".yaml"))
            and kind == "blob"
            for path, kind in files.items()
        )

        checks = {
            "README": any(
                "/" not in path
                and path.startswith("readme")
                and kind == "blob"
                for path, kind in files.items()
            ),
            "LICENSE": any(
                "/" not in path
                and path.startswith(("license", "copying"))
                and kind == "blob"
                for path, kind in files.items()
            ),
            ".gitignore": files.get(".gitignore") == "blob",
            "tests folder": has_tests
        }

        community_checks = {
            "SECURITY.md": document_exists("security.md"),
            "CONTRIBUTING.md": document_exists("contributing.md"),
            "CODE_OF_CONDUCT.md": document_exists(
                "code_of_conduct.md"
            ),
            "CHANGELOG.md": document_exists("changelog.md")
        }

        recommendations = {
            "README": "Add a README with usage instructions.",
            "LICENSE": "Choose and add an open-source license.",
            ".gitignore": "Add a .gitignore file.",
            "tests folder": "Add or document automated tests."
        }

        community_recommendations = {
            "SECURITY.md": "Add a security vulnerability reporting policy.",
            "CONTRIBUTING.md": "Add contribution guidelines.",
            "CODE_OF_CONDUCT.md": "Add a community code of conduct.",
            "CHANGELOG.md": "Add a changelog to track releases."
        }

        score = int(
            sum(checks.values()) / len(checks) * 100
        )

        community_score = int(
            sum(community_checks.values())
            / len(community_checks) * 100
        )

        suggestions = []
        community_suggestions = []

        for name, passed in checks.items():
            if not passed:
                suggestions.append(recommendations[name])

        for name, passed in community_checks.items():
            if not passed:
                community_suggestions.append(
                    community_recommendations[name]
                )

        if not metadata.get("description"):
            suggestions.append("Add a repository description.")

        if metadata.get("archived"):
            suggestions.append("This repository is archived.")

        if not has_ci:
            suggestions.append(
                "Consider adding GitHub Actions workflows."
            )

        if not scan_complete:
            suggestions.append(
                "GitHub returned a truncated file tree. "
                "Some files may not have been detected."
            )

        pushed_at = metadata.get("pushed_at")
        days_since_push = None
        activity = "Unknown"

        if pushed_at:
            try:
                last_push = datetime.fromisoformat(
                    pushed_at.replace("Z", "+00:00")
                )

                if last_push.tzinfo is None:
                    last_push = last_push.replace(
                        tzinfo=timezone.utc
                    )

                days_since_push = max(
                    0,
                    (datetime.now(timezone.utc) - last_push).days
                )

                if days_since_push <= 30:
                    activity = "Recently updated"
                elif days_since_push <= 90:
                    activity = "Updated within 90 days"
                else:
                    activity = "No recent pushes"

            except (ValueError, TypeError):
                pass

        if metadata.get("archived"):
            activity = "Archived"

        print("\n===== REPOGUARD ANALYSIS =====")
        print(f"Repository: {metadata['full_name']}")
        print(f"Language: {metadata.get('language') or 'Unknown'}")
        print(f"Stars: {metadata.get('stargazers_count', 0)}")
        print(f"Forks: {metadata.get('forks_count', 0)}")
        print(f"Activity: {activity}")
        print(f"Health Score: {score}/100")
        print(f"Community Score: {community_score}/100")
        print(f"GitHub Actions workflows: {has_ci}")
        print(f"Complete tree scan: {scan_complete}")

        print("\n===== HEALTH CHECKS =====")

        for name, passed in checks.items():
            status = "[OK]" if passed else "[NOT DETECTED]"
            print(f"{status} {name}")

        print("\n===== COMMUNITY CHECKS =====")

        for name, passed in community_checks.items():
            status = "[OK]" if passed else "[NOT DETECTED]"
            print(f"{status} {name}")

        print("\n===== RECOMMENDATIONS =====")

        for suggestion in suggestions + community_suggestions:
            print(f"- {suggestion}")

        return {
            "repository": metadata["full_name"],
            "score": score,
            "checks": checks,
            "recommendations": suggestions,
            "community_score": community_score,
            "community_checks": community_checks,
            "community_recommendations": community_suggestions,
            "description": metadata.get("description"),
            "stars": metadata.get("stargazers_count", 0),
            "forks": metadata.get("forks_count", 0),
            "language": metadata.get("language") or "Unknown",
            "open_issues": metadata.get("open_issues_count", 0),
            "created_at": metadata.get("created_at"),
            "updated_at": metadata.get("updated_at"),
            "pushed_at": pushed_at,
            "archived": metadata.get("archived", False),
            "default_branch": metadata.get("default_branch"),
            "activity": activity,
            "days_since_push": days_since_push,
            "has_ci": has_ci,
            "scan_complete": scan_complete,
            "files_scanned": len(files)
        }

    except HTTPError as error:
        if error.code == 404:
            print("Repository not found or not public.")
        elif error.code in (403, 429):
            print("GitHub API rate limit or access restriction.")
        else:
            print(f"GitHub API error: {error.code}")

    except URLError as error:
        print(f"Connection error: {error.reason}")

    except TimeoutError:
        print("GitHub connection timed out.")

    return None
