# Contributing to Stock Sentiment Analyzer

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to the project.

## Code of Conduct

Please review our [Code of Conduct](CODE_OF_CONDUCT.md) before contributing. We are committed to providing a welcoming and inclusive environment for all contributors.

## Getting Started

1. Fork the repository on GitHub
2. Clone your fork locally:
   ```bash
   git clone https://github.com/YOUR_USERNAME/stock-sentiment-analyzer.git
   cd stock-sentiment-analyzer
   ```
3. Create a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```
4. Install development dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Development Workflow

### Creating a Feature Branch

Create a new branch for your feature or bugfix:
```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bugfix-name
```

Use descriptive branch names that clearly indicate the purpose of your changes.

### Making Changes

1. Make your changes to the codebase
2. Write or update tests as needed
3. Ensure all tests pass:
   ```bash
   pytest
   ```
4. Format your code with black:
   ```bash
   black main.py test_main.py
   ```
5. Check for linting issues:
   ```bash
   flake8 main.py test_main.py
   ```
6. Run type checking:
   ```bash
   mypy main.py --ignore-missing-imports
   ```

### Commit Messages

Write clear, descriptive commit messages:
- Use the imperative mood ("Add feature" not "Added feature")
- Keep the first line under 50 characters
- Reference issues when applicable (e.g., "Fixes #123")
- Example: `Add sentiment summary statistics to output`

### Testing

All contributions must include tests:
- Write unit tests for new functionality
- Ensure existing tests still pass
- Aim for at least 80% code coverage
- Run tests with coverage:
  ```bash
  pytest --cov=. --cov-report=term-missing
  ```

## Submitting Changes

1. Push your branch to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```
2. Open a Pull Request on GitHub with:
   - Clear title describing the changes
   - Description of what was changed and why
   - Reference to any related issues
   - Screenshots or examples if applicable

3. Ensure all CI/CD checks pass (linting, tests, type checking)

## Pull Request Guidelines

- Keep PRs focused on a single feature or fix
- Include tests for new functionality
- Update documentation if needed
- Ensure code follows project style guidelines
- Be responsive to review feedback

## Code Style

This project follows these standards:

- **Formatting**: Black (line length: 88)
- **Linting**: Flake8
- **Type Hints**: MyPy
- **Testing**: Pytest

All code must pass these checks before merging.

## Documentation

- Update README.md if adding new features
- Add docstrings to all functions and classes
- Include type hints in function signatures
- Comment complex logic

## Reporting Issues

When reporting bugs, please include:
- Clear description of the issue
- Steps to reproduce
- Expected behavior
- Actual behavior
- Python version and OS
- Relevant error messages or logs

## Questions?

Feel free to open an issue for questions or discussions about the project.

## License

By contributing to this project, you agree that your contributions will be licensed under the MIT License.

Thank you for contributing!
