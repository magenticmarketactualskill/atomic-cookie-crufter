# Contributing to AtomicCookieCrufter

Thank you for your interest in contributing to AtomicCookieCrufter! This document provides guidelines and instructions for contributing.

## Code of Conduct

By participating in this project, you agree to maintain a respectful and inclusive environment for everyone.

## How to Contribute

### Reporting Bugs

If you find a bug, please create an issue on GitHub with:
- A clear, descriptive title
- Steps to reproduce the issue
- Expected behavior vs actual behavior
- Your environment (OS, Python version, etc.)
- Any relevant error messages or logs

### Suggesting Enhancements

Enhancement suggestions are welcome! Please create an issue with:
- A clear description of the enhancement
- Use cases and benefits
- Any implementation ideas you have

### Pull Requests

1. Fork the repository
2. Create a new branch for your feature (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests and ensure they pass
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to your branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## Development Setup

### Prerequisites

- Python 3.8 or higher
- Git

### Setup Steps

```bash
# Clone your fork
git clone https://github.com/yourusername/atomiccookiecrufter.git
cd atomiccookiecrufter

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode with dev dependencies
pip install -e ".[dev]"
```

## Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=atomiccookiecrufter

# Run specific test file
pytest tests/test_config.py

# Run specific test
pytest tests/test_config.py::test_config_initialization
```

## Code Style

This project uses:
- **Black** for code formatting
- **Flake8** for linting
- **MyPy** for type checking

Before submitting a PR, please run:

```bash
# Format code
black atomiccookiecrufter tests

# Check linting
flake8 atomiccookiecrufter tests

# Type checking
mypy atomiccookiecrufter
```

## Commit Messages

- Use clear, descriptive commit messages
- Start with a verb in present tense (Add, Fix, Update, etc.)
- Reference issue numbers when applicable

Examples:
- `Add template update functionality`
- `Fix validation error for nested directories`
- `Update documentation for link command`

## Documentation

- Update README.md if you add new features
- Add docstrings to new functions and classes
- Update CHANGELOG.md following Keep a Changelog format

## Testing Guidelines

- Write tests for new features
- Ensure existing tests pass
- Aim for high test coverage
- Use descriptive test names
- Use pytest fixtures for common setup

## Questions?

Feel free to open an issue for any questions or clarifications needed.

Thank you for contributing to AtomicCookieCrufter! 🎉
