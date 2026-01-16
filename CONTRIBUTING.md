# Contributing to OCTO-AGI

Thank you for your interest in contributing to OCTO-AGI! This document provides guidelines and instructions for contributing.

## Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Focus on the best outcome for the project and community

## Getting Started

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/YOUR_USERNAME/octo-agi.git
   cd octo-agi
   ```
3. Create a new branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```

## Development Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   pip install -r requirements-dev.txt
   ```

2. Run tests to ensure everything works:
   ```bash
   python -m pytest tests/
   ```

## Making Changes

1. Make your changes in your feature branch
2. Follow the coding standards (see below)
3. Add tests for new functionality
4. Ensure all tests pass
5. Update documentation as needed

## Coding Standards

- Follow PEP 8 style guide for Python code
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and concise
- Comment complex logic

## Testing

- Write unit tests for new features
- Ensure all tests pass before submitting
- Aim for high test coverage
- Run tests with: `python -m pytest tests/`

## Submitting Changes

1. Commit your changes:
   ```bash
   git add .
   git commit -m "Description of changes"
   ```

2. Push to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```

3. Open a Pull Request:
   - Provide a clear title and description
   - Reference any related issues
   - Explain what changes you made and why

## Pull Request Guidelines

- One feature/fix per pull request
- Include tests for new functionality
- Update documentation
- Ensure CI checks pass
- Respond to review feedback promptly

## Reporting Issues

When reporting issues, please include:
- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Environment details (OS, Python version, etc.)
- Error messages or logs

## Questions?

If you have questions:
- Check existing documentation
- Search existing issues
- Open a new issue with your question

Thank you for contributing!
