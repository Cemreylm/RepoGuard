# RepoGuard 🛡️

An open-source tool for analyzing GitHub repository health.

## Live Demo

Try RepoGuard online for free:

https://repoguard-sy7w.onrender.com

## Features

- GitHub repository analysis
- Local repository analysis
- Repository health score (0-100)
- README detection
- LICENSE detection
- .gitignore detection
- Tests directory detection
- Improvement recommendations
- Web interface
- Command-line interface
- 14 automated tests
- GitHub Actions CI

## Installation

```bash
git clone https://github.com/Cemreylm/RepoGuard.git
cd RepoGuard
pip install -r requirements.txt
```

## Usage

Run the command-line interface:

```bash
python main.py
```

Run the web application:

```bash
python app.py
```

Open http://localhost:5000 in your browser.

## Limitations

RepoGuard checks basic repository structure, not code quality or security.

The GitHub API has rate limits.
The free hosted demo may take time to start.

## Contributing

Contributions, bug reports and feature suggestions are welcome!

## Version

v0.6.0

## License

MIT License

## Developer

Cemreylm
