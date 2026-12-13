
from urllib.parse import urlparse
from repoguard.github_api import analyze_github_repository


def parse_github_url(url):
    parsed = urlparse(url.strip())

    if parsed.scheme not in ("http", "https"):
        return None

    if parsed.netloc.lower() != "github.com":
        return None

    parts = parsed.path.strip("/").split("/")

    if len(parts) != 2 or not all(parts):
        return None

    owner, repo = parts

    if repo.endswith(".git"):
        repo = repo[:-4]

    if not repo:
        return None

    return owner, repo


def main():
    print("================================")
    print("       REPOGUARD v0.5")
    print("================================")

    url = input("Enter GitHub repository URL: ")

    result = parse_github_url(url)

    if result is None:
        print("Invalid GitHub repository URL.")
        return

    owner, repo = result

    analyze_github_repository(owner, repo)


if __name__ == "__main__":
    main()
