
from flask import Flask, render_template, request
from main import parse_github_url
from repoguard.github_api import analyze_github_repository

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    url = ""

    if request.method == "POST":
        url = request.form.get("url", "")
        parsed = parse_github_url(url)

        if parsed is None:
            error = "Invalid GitHub repository URL."
        else:
            owner, repo = parsed
            result = analyze_github_repository(owner, repo)

            if result is None:
                error = "Repository not found or GitHub API unavailable."

    return render_template(
        "index.html",
        result=result,
        error=error,
        url=url
    )


if __name__ == "__main__":
    app.run(port=5000)
