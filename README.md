# RepoGuard 🛡️

![Version](https://img.shields.io/badge/version-0.8.0-blue)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Tests](https://github.com/Cemreylm/RepoGuard/actions/workflows/tests.yml/badge.svg)

RepoGuard is a free, open-source developer tool that helps developers evaluate GitHub repository structure, community documentation, and project activity.

## Live Demo

https://repoguard-sy7w.onrender.com

Free to use. No account required.

## Why RepoGuard?

Maintaining a well-organized open-source repository can be challenging. RepoGuard helps developers identify missing project files, improve community documentation, and follow open-source best practices.

## Features

### Repository Health

- Repository health score (0-100)
- README and LICENSE detection
- .gitignore detection
- Recursive repository tree analysis
- Nested test directory and test file detection

### Community Standards

- Community score (0-100)
- SECURITY.md detection
- CONTRIBUTING.md detection
- CODE_OF_CONDUCT.md detection
- CHANGELOG.md detection
- Community documentation recommendations

### Repository Insights

- GitHub stars and forks
- Programming language
- Open issues and pull requests
- Default branch
- Last push date
- Repository activity
- Archived repository detection
- GitHub Actions workflow detection
- Repository entry count
- Incomplete scan warnings

### Developer Experience

- Modern responsive web dashboard
- Command-line interface
- Local repository analysis
- 24 automated tests
- GitHub Actions CI
- Actionable improvement recommendations

## Installation

```bash
git clone https://github.com/Cemreylm/RepoGuard.git
cd RepoGuard
pip install -r requirements.txt
```

## Usage

### Command-Line Interface

```bash
python main.py
```

Enter a public GitHub repository URL when prompted.

### Web Application

```bash
python app.py
```

Open http://localhost:5000 in your browser.

## Running Tests

```bash
pip install pytest
python -m pytest -v
```

## Technology Stack

- Python
- Flask
- GitHub REST API
- HTML, CSS and JavaScript
- Pytest
- GitHub Actions
- Render

## Limitations

RepoGuard evaluates repository structure and documentation.

It does not perform source code quality analysis, vulnerability scanning, or test execution.

Test detection is based on common file and directory naming conventions.

GitHub Actions detection confirms workflow file presence, not successful workflow execution.

Large repositories may return incomplete file trees, which can affect scores.

GitHub API rate limits may temporarily restrict analysis.

The free hosted demo may take time to start.

## Roadmap

- Exportable analysis reports
- Improved repository scoring
- Additional language-specific checks
- Accessibility improvements
- Community-driven features

## Contributing

Contributions are welcome!

You can help by:

- Reporting bugs
- Suggesting features
- Improving documentation
- Adding automated tests
- Submitting pull requests

## Version

v0.8.0

## License

MIT License

## Developer

Developed and maintained by [Cemreylm](https://github.com/Cemreylm).

Built to help developers create better open-source repositories.
