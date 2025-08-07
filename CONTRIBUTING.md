# Contributing to Hypergraph Neural Networks for Molecular Property Prediction

We welcome contributions to this project! This document provides guidelines for contributing.

## How to Contribute

### Reporting Issues
- Use the GitHub issue tracker to report bugs or request features
- Provide detailed descriptions and steps to reproduce issues
- Include system information (Python version, OS, etc.)

### Development Setup

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/NilkanthSuthar/hypergraph-molecular-prediction.git
   cd hypergraph-molecular-prediction
   ```

3. **Create a development environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   pip install -e .
   ```

4. **Create a feature branch:**
   ```bash
   git checkout -b feature/your-feature-name
   ```

### Code Style

- Follow PEP 8 Python style guidelines
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Include type hints where appropriate

### Testing

- Add tests for new functionality
- Ensure all tests pass before submitting
- Run tests with: `pytest tests/`

### Documentation

- Update README.md if adding new features
- Add docstrings to new functions
- Update examples in notebooks if needed

### Submitting Changes

1. **Commit your changes** with clear commit messages
2. **Push to your fork:**
   ```bash
   git push origin feature/your-feature-name
   ```
3. **Create a Pull Request** on GitHub

## Development Guidelines

### Adding New Models
- Place model implementations in the `src/` directory
- Follow the existing code structure and naming conventions
- Add comprehensive docstrings and type hints
- Include example usage in docstrings

### Working with Notebooks
- Clear all outputs before committing notebooks
- Ensure notebooks run from start to finish
- Add markdown cells explaining the methodology

### Data and Results
- Don't commit large datasets to the repository
- Include scripts to download/generate data
- Commit representative results and visualizations

## Pull Request Process

1. Ensure your code follows the style guidelines
2. Update documentation as needed
3. Add tests for new functionality
4. Make sure all tests pass
5. Update the changelog if applicable
6. Request review from maintainers

## Bug Reports

When filing bug reports, please include:
- Python version and operating system
- Steps to reproduce the issue
- Expected vs. actual behavior
- Error messages and stack traces
- Minimal example code that reproduces the issue

## Feature Requests

For feature requests, please:
- Describe the motivation and use case
- Provide examples of how the feature would be used
- Consider implementation complexity
- Discuss how it fits with the project's goals

## License

By contributing to this project, you agree that your contributions will be licensed under the MIT License.

## Recognition

Contributors will be acknowledged in the project documentation and release notes.

Thank you for contributing to the advancement of molecular property prediction!
