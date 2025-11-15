# My Python Project

A well-structured Python project template with best practices, testing, and documentation.

## Features

- Clean project structure following Python best practices
- Virtual environment setup
- Comprehensive testing with pytest
- Code formatting with Black
- Type checking with mypy
- Linting with flake8
- Example application with CLI interface

## Project Structure

```
my_python_project/
├── src/
│   └── my_python_project/
│       ├── __init__.py
│       ├── main.py          # Main application entry point
│       └── utils.py         # Utility functions
├── tests/
│   ├── __init__.py
│   ├── test_main.py         # Tests for main module
│   └── test_utils.py        # Tests for utilities
├── docs/                    # Documentation directory
├── venv/                    # Virtual environment
├── .gitignore              # Git ignore rules
├── requirements.txt        # Project dependencies
├── setup.py               # Package setup configuration
├── pyproject.toml         # Modern Python project configuration
└── README.md              # This file
```

## Installation

### 1. Activate Virtual Environment

```bash
# On Linux/Mac
source venv/bin/activate

# On Windows
venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Install Package in Development Mode

```bash
pip install -e .
```

## Usage

### Run the Application

```bash
# Basic greeting
python -m my_python_project.main

# Custom greeting
python -m my_python_project.main --name "Alice"

# Calculate sum
python -m my_python_project.main --sum 1 2 3 4 5

# Verbose mode
python -m my_python_project.main --verbose

# Using installed command (after pip install -e .)
my-python-project --name "Bob" --sum 10 20 30
```

### Run Tests

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=src/my_python_project --cov-report=html

# Run specific test file
pytest tests/test_main.py

# Run with verbose output
pytest -v
```

### Code Quality

```bash
# Format code with Black
black src/ tests/

# Check code style with flake8
flake8 src/ tests/

# Type checking with mypy
mypy src/
```

## Development

### Adding New Features

1. Create new modules in `src/my_python_project/`
2. Write corresponding tests in `tests/`
3. Update this README with new functionality
4. Run tests to ensure everything works

### Testing Guidelines

- Write tests for all new features
- Aim for high code coverage (>80%)
- Use descriptive test names
- Follow the Arrange-Act-Assert pattern

## Requirements

- Python 3.9 or higher
- pip (Python package installer)

## Dependencies

### Core Dependencies
- `requests` - HTTP library for API calls
- `python-dotenv` - Environment variable management

### Development Dependencies
- `pytest` - Testing framework
- `pytest-cov` - Coverage reporting
- `black` - Code formatter
- `flake8` - Linting tool
- `mypy` - Type checker

## Contributing

1. Create a new branch for your feature
2. Write tests for your changes
3. Ensure all tests pass
4. Format code with Black
5. Submit a pull request

## License

MIT License - feel free to use this template for your projects!

## Author

Your Name - your.email@example.com

## Changelog

### Version 0.1.0 (Initial Release)
- Project structure setup
- Basic CLI application
- Testing framework
- Development tools configuration
