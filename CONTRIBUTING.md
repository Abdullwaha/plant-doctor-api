# Contributing to DeepLeaf API

Thank you for your interest in contributing to DeepLeaf API! This document provides guidelines and instructions for contributing.

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [How to Contribute](#how-to-contribute)
- [Development Guidelines](#development-guidelines)
- [Pull Request Process](#pull-request-process)
- [Reporting Bugs](#reporting-bugs)
- [Feature Requests](#feature-requests)

## Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inspiring community for all. Please be respectful and constructive in all interactions.

### Expected Behavior

- Be respectful and inclusive
- Accept constructive criticism gracefully
- Focus on what is best for the community
- Show empathy towards other community members

## Getting Started

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/deepleaf-api.git
   cd deepleaf-api
   ```

2. **Set up development environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   pip install -r requirements-dev.txt  # If available
   ```

3. **Create a branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

## How to Contribute

### Types of Contributions

- **Bug Fixes**: Fix issues in the codebase
- **New Features**: Add new functionality
- **Documentation**: Improve or add documentation
- **Tests**: Add or improve test coverage
- **Performance**: Optimize code performance
- **Code Quality**: Refactor or improve code structure

### Development Workflow

1. **Pick an issue** or create one describing what you want to work on
2. **Discuss** your approach in the issue comments
3. **Implement** your changes
4. **Test** your changes thoroughly
5. **Submit** a pull request

## Development Guidelines

### Code Style

- Follow PEP 8 style guide for Python code
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and concise

### Example:

```python
def calculate_confidence(probabilities: torch.Tensor) -> float:
    """
    Calculate the confidence score from model probabilities.
    
    Args:
        probabilities: Tensor of class probabilities
        
    Returns:
        Confidence score as a percentage (0-100)
    """
    max_prob = torch.max(probabilities)
    return round(max_prob.item() * 100, 2)
```

### Commit Messages

Write clear, descriptive commit messages:

**Good:**
```
Add image validation for file size limits

- Implement 10MB file size check
- Add error message for oversized files
- Update tests for validation
```

**Bad:**
```
fixed stuff
```

### Testing

- Write tests for new features
- Ensure all tests pass before submitting PR
- Aim for high code coverage

```bash
pytest tests/
```

### Documentation

- Update README.md if adding features
- Add docstrings to new functions
- Update API documentation if changing endpoints

## Pull Request Process

### Before Submitting

- [ ] Code follows project style guidelines
- [ ] All tests pass
- [ ] Documentation is updated
- [ ] Commit messages are clear
- [ ] Branch is up to date with main

### Submitting a PR

1. **Push your branch**
   ```bash
   git push origin feature/your-feature-name
   ```

2. **Create Pull Request** on GitHub
   - Use a clear, descriptive title
   - Reference any related issues
   - Describe what changes you made and why
   - Include screenshots if relevant

3. **PR Template**

   ```markdown
   ## Description
   Brief description of changes
   
   ## Type of Change
   - [ ] Bug fix
   - [ ] New feature
   - [ ] Documentation update
   - [ ] Performance improvement
   
   ## Related Issues
   Fixes #123
   
   ## Testing
   - [ ] Tested locally
   - [ ] All tests pass
   - [ ] Added new tests
   
   ## Checklist
   - [ ] Code follows style guidelines
   - [ ] Documentation updated
   - [ ] No breaking changes
   ```

### Review Process

1. Maintainers will review your PR
2. Address any requested changes
3. Once approved, your PR will be merged

## Reporting Bugs

### Before Reporting

- Check if the bug has already been reported
- Verify it's actually a bug (not expected behavior)
- Collect relevant information

### Bug Report Template

```markdown
**Describe the bug**
A clear description of what the bug is.

**To Reproduce**
Steps to reproduce:
1. Send request to '...'
2. With parameters '...'
3. See error

**Expected behavior**
What you expected to happen.

**Actual behavior**
What actually happened.

**Screenshots**
If applicable, add screenshots.

**Environment:**
- OS: [e.g., Ubuntu 22.04]
- Python version: [e.g., 3.11]
- API version: [e.g., 1.0.0]

**Additional context**
Any other relevant information.
```

## Feature Requests

We welcome feature requests! Please provide:

1. **Use case**: Why is this feature needed?
2. **Proposed solution**: How should it work?
3. **Alternatives**: Other approaches you considered
4. **Additional context**: Any other relevant information

### Feature Request Template

```markdown
**Is your feature request related to a problem?**
A clear description of the problem.

**Describe the solution you'd like**
What you want to happen.

**Describe alternatives considered**
Other solutions you've considered.

**Additional context**
Any other context or screenshots.
```

## Priority Labels

- **P0 - Critical**: Security issues, data loss, complete breakage
- **P1 - High**: Major features, important bugs
- **P2 - Medium**: Minor features, non-critical bugs
- **P3 - Low**: Nice-to-have features, minor improvements

## Development Setup Tips

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test file
pytest tests/test_api.py
```

### Code Formatting

```bash
# Format code
black app.py

# Check formatting
black --check app.py
```

### Linting

```bash
# Run pylint
pylint app.py

# Run flake8
flake8 app.py
```

## Getting Help

- **GitHub Discussions**: Ask questions, share ideas
- **Issues**: Report bugs, request features
- **Email**: contact@deepleaf-api.com

## Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- Project documentation

Thank you for contributing to DeepLeaf API! 🌿
