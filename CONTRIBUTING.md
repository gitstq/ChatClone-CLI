# Contributing to ChatClone-CLI 🎭

Thank you for your interest in contributing to ChatClone-CLI! This document provides guidelines for contributing.

## 🛠️ Development Setup

### Prerequisites
- Python 3.8 or higher
- No external dependencies required!

### Setup
```bash
# Clone the repository
git clone https://github.com/gitstq/ChatClone-CLI.git
cd ChatClone-CLI

# Install in development mode
pip install -e .

# Run tests
python -m unittest tests.test_chatclone -v

# Run CLI
python -m chatclone --help
python -m chatclone demo
```

## 📋 Contribution Workflow

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feat/your-feature`)
3. **Make** your changes
4. **Test** your changes (`python -m unittest tests.test_chatclone -v`)
5. **Commit** with conventional commits (`git commit -m 'feat: add new feature'`)
6. **Push** to your fork (`git push origin feat/your-feature`)
7. **Open** a Pull Request

## 📝 Commit Convention

We follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:

- `feat:` New features
- `fix:` Bug fixes
- `docs:` Documentation updates
- `refactor:` Code refactoring
- `test:` Test additions or modifications
- `chore:` Build process or auxiliary tool changes

## 🏗️ Project Structure

```
ChatClone-CLI/
├── chatclone/
│   ├── __init__.py          # Package init
│   ├── __main__.py          # CLI entry point
│   ├── core/
│   │   ├── models.py        # Data models
│   │   ├── parser.py        # Chat history parser
│   │   └── engine.py        # Main engine
│   ├── analyzers/
│   │   ├── style.py         # Style analyzer
│   │   └── privacy.py       # Privacy sanitizer
│   ├── generators/
│   │   └── style.py         # Style generator
│   ├── importers/
│   │   └── platforms.py     # Platform importers
│   ├── ui/
│   │   └── dashboard.py     # TUI dashboard
│   └── utils/
│       └── helpers.py       # Utility functions
├── tests/
│   └── test_chatclone.py    # Test suite (40 tests)
├── data/
│   └── samples/             # Sample data
├── pyproject.toml
├── LICENSE
└── README.md
```

## 🧪 Testing

- All contributions must pass existing tests
- Add new tests for new features
- Aim for comprehensive test coverage

## 💬 Questions?

Feel free to open an [Issue](https://github.com/gitstq/ChatClone-CLI/issues) for any questions or discussions.
