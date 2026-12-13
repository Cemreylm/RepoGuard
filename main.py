
from repoguard.github_api import analyze_github_repository


def main():
    print("================================")
    print("       REPOGUARD v0.3")
    print("================================")

    owner = input("GitHub username: ").strip()
    repo = input("Repository name: ").strip()

    if not owner or not repo:
        print("Username and repository name are required.")
        return

    analyze_github_repository(owner, repo)


if __name__ == "__main__":
    main()
