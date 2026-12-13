
# RepoGuard

![Tests](https://github.com/Cemreylm/RepoGuard/actions/workflows/tests.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.10+-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Version](https://img.shields.io/badge/Version-0.5-orange)

RepoGuard is an open-source Python tool that analyzes GitHub
repositories, calculates a basic repository health score,
and provides actionable improvement recommendations.

## Features

- Analyze public GitHub repositories using their URLs
- Local repository analysis module
- README detection
- License detection
- Gitignore detection
- Test directory detection
- Repository health score (0-100)
- Repository description and programming language
- GitHub stars and forks
- Open issues and pull requests
- Repository creation and update dates
- Archived repository detection
- Automatic improvement recommendations
- GitHub URL validation
- 11 automated tests
- GitHub Actions integration
- No API key required for basic usage

## Installation

Requirements:

- Python 3.10 or newer
- Git
- Internet connection for GitHub analysis

```bash
git clone https://github.com/Cemreylm/RepoGuard.git
cd RepoGuard
```

## Usage

Run the following command:

```bash
python main.py
```

Enter a public GitHub repository URL:

```text
https://github.com/Cemreylm/RepoGuard
```

## Example Output

```text
================================
       REPOGUARD v0.5
================================

Repository: Cemreylm/RepoGuard
Language: Python

===== HEALTH CHECKS =====

[OK] README
[OK] LICENSE
[OK] .gitignore
[OK] tests folder

Repository Health Score: 100/100

===== RECOMMENDATIONS =====

All basic checks passed!
```

## Scoring System

| Check | Points |
|---|---:|
| README | 25 |
| LICENSE | 25 |
| .gitignore | 25 |
| Tests directory | 25 |
| Total | 100 |

The score measures basic repository structure.
It does not measure code quality or security.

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
- [x] GitHub API unit tests
- [x] Repository recommendations
- [x] GitHub URL support
- [x] URL validation tests
- [ ] Command-line arguments
- [ ] Web dashboard
- [ ] JSON reports
- [ ] HTML reports
- [ ] Security checks
- [ ] PyPI distribution

## Contributing

Contributions are welcome!

You can help by:

- Reporting bugs
- Suggesting new features
- Improving documentation
- Writing tests
- Submitting pull requests

## Limitations

RepoGuard currently supports public GitHub repositories.
GitHub API rate limits may apply.

## License

This project is licensed under the MIT License.

## Author

Developed and maintained by Cemreylm.

https://github.com/Cemreylm
