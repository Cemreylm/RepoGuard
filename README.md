
# RepoGuard

![Tests](https://github.com/Cemreylm/RepoGuard/actions/workflows/tests.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.10+-blue)
![License](https://img.shields.io/badge/License-MIT-green)

RepoGuard is an open-source Python tool that analyzes
public GitHub repositories and calculates a basic
repository health score.

## Features

- Public GitHub repository analysis
- Local repository analysis module
- README detection
- License detection
- Gitignore detection
- Test directory detection
- Repository health score (0-100)
- GitHub stars and forks information
- Automated testing with GitHub Actions
- No API key required for basic public repository analysis

## Installation

Requirements: Python 3.10 or newer and Git.

```bash
git clone https://github.com/Cemreylm/RepoGuard.git
cd RepoGuard
```

## Usage

```bash
python main.py
```

Enter a GitHub username and repository name.

Example:

```text
GitHub username: Cemreylm
Repository name: RepoGuard
```

## Scoring System

| Check | Points |
|---|---:|
| README | 25 |
| LICENSE | 25 |
| .gitignore | 25 |
| Tests directory | 25 |
| Total | 100 |

The score measures basic repository structure,
not code quality or security.

## Running Tests

```bash
python -m pip install pytest
python -m pytest -v
```

## Roadmap

- [x] Local repository analysis
- [x] GitHub API integration
- [x] Repository scoring system
- [x] Automated tests
- [x] GitHub Actions
- [ ] GitHub API unit tests
- [ ] Command-line arguments
- [ ] Security checks
- [ ] JSON reports
- [ ] HTML reports
- [ ] PyPI distribution

## Contributing

Contributions, bug reports and feature suggestions
are welcome.

Feel free to open an issue or submit a pull request.

## License

MIT License.
