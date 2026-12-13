import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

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
        contents = get_github_data(f"{url}/contents")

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
                and kind == "file"
                for name, kind in files.items()
            ),
            ".gitignore": files.get(".gitignore") == "file",
            "tests folder": files.get("tests") == "dir"
        }

        community_checks = {
            "SECURITY.md": files.get("security.md") == "file",
            "CONTRIBUTING.md": files.get("contributing.md") == "file",
            "CODE_OF_CONDUCT.md": files.get("code_of_conduct.md") == "file",
            "CHANGELOG.md": files.get("changelog.md") == "file"
        }

        recommendations = {
            "README": "Add a README with usage instructions.",
            "LICENSE": "Choose and add an open-source license.",
            ".gitignore": "Add a .gitignore file.",
            "tests folder": "Add automated tests."
        }

        community_recommendations = {
            "SECURITY.md": "Add a security vulnerability reporting policy.",
            "CONTRIBUTING.md": "Add contribution guidelines.",
            "CODE_OF_CONDUCT.md": "Add a community code of conduct.",
            "CHANGELOG.md": "Add a changelog to track releases."
        }

        score = int(sum(checks.values()) / len(checks) * 100)

        community_score = int(
            sum(community_checks.values()) / len(community_checks) * 100
        )

        print("\n===== REPOGUARD ANALYSIS =====")
        print(f"Repository: {metadata['full_name']}")
        print(f"Description: {metadata.get('description') or 'Missing'}")
        print(f"Language: {metadata.get('language') or 'Unknown'}")
        print(f"Stars: {metadata['stargazers_count']}")
        print(f"Forks: {metadata['forks_count']}")
        print(f"Open issues and PRs: {metadata['open_issues_count']}")
        print(f"Created: {metadata['created_at']}")
        print(f"Updated: {metadata['updated_at']}")
        print(f"Archived: {metadata['archived']}")

        print("\n===== HEALTH CHECKS =====")

        for name, result in checks.items():
            status = "[OK]" if result else "[MISSING]"
            print(f"{status} {name}")

        print(f"\nRepository Health Score: {score}/100")

        print("\n===== SECURITY & COMMUNITY CHECKS =====")

        for name, result in community_checks.items():
            status = "[OK]" if result else "[MISSING]"
            print(f"{status} {name}")

        print(f"\nCommunity Score: {community_score}/100")

        print("\n===== RECOMMENDATIONS =====")

        suggestions = []
        community_suggestions = []

        for name, result in checks.items():
            if not result:
                suggestions.append(recommendations[name])

        for name, result in community_checks.items():
            if not result:
                community_suggestions.append(
                    community_recommendations[name]
                )

        if not metadata.get("description"):
            suggestions.append("Add a repository description.")

        if metadata.get("archived"):
            suggestions.append("This repository is archived.")

        all_suggestions = suggestions + community_suggestions

        if all_suggestions:
            for suggestion in all_suggestions:
                print(f"- {suggestion}")
        else:
            print("All checks passed!")

        return {
            "score": score,
            "checks": checks,
            "repository": metadata["full_name"],
            "recommendations": suggestions,
            "community_score": community_score,
            "community_checks": community_checks,
            "community_recommendations": community_suggestions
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
