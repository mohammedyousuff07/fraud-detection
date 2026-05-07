# Contributing to Car Insurance Fraud Detection System

Thank you for your interest in contributing to this project! This document provides guidelines and instructions for contributing.

## Code of Conduct

- Be respectful and professional
- Provide constructive feedback
- Focus on code quality and maintainability
- Respect intellectual property

## How to Contribute

### 1. Report Issues

If you find a bug or have a suggestion:
- Check if the issue already exists
- Provide a clear description
- Include steps to reproduce (for bugs)
- Attach screenshots or logs if relevant

### 2. Submit Code Changes

#### Setup Development Environment

```bash
# Clone the repository
git clone <repository-url>
cd aiml

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
pip install -e .  # For development
```

#### Code Style Guidelines

- Follow PEP 8 style guidelines
- Use 4 spaces for indentation
- Keep lines under 100 characters
- Use meaningful variable and function names
- Add docstrings to functions and classes

#### Before Submitting

1. **Test Your Code**
   ```bash
   pytest tests/
   ```

2. **Format Code**
   ```bash
   black *.py
   ```

3. **Check for Linting Issues**
   ```bash
   flake8 *.py
   ```

4. **Update Documentation**
   - Update README if needed
   - Add docstrings
   - Include examples

### 3. Pull Request Process

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Make changes and commit: `git commit -am 'Add feature description'`
4. Push to branch: `git push origin feature/your-feature`
5. Submit Pull Request with:
   - Clear description of changes
   - Reference to related issues
   - Test results

### 4. Documentation

- Maintain updated README
- Add comments for complex logic
- Document new parameters
- Provide usage examples

## Project Structure

```
aiml/
├── app.py              # Streamlit frontend
├── train_model.py      # Training pipeline
├── config.py           # Configuration
├── utils.py            # Utility functions
├── requirements.txt    # Dependencies
├── README.md          # Documentation
├── CONTRIBUTING.md    # This file
└── tests/             # Test cases
```

## Areas for Contribution

- **Features**: New prediction capabilities, enhanced UI
- **Testing**: Unit tests, integration tests
- **Documentation**: Tutorials, API docs, examples
- **Performance**: Optimization, refactoring
- **Bug Fixes**: Issue resolution

## Questions?

Feel free to open an issue or contact the maintainers.

---

**Thank you for contributing!** ❤️
