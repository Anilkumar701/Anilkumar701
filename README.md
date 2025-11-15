# Python Project

A well-structured Python project template with best practices.

## Project Structure

```
.
├── main.py                 # Application entry point
├── src/                    # Source code
│   ├── __init__.py
│   ├── app.py             # Main application logic
│   ├── config.py          # Configuration management
│   └── utils/             # Utility modules
│       ├── __init__.py
│       └── logger.py      # Logging utilities
├── tests/                 # Test files
│   ├── __init__.py
│   └── test_app.py
├── data/                  # Data files (created automatically)
├── logs/                  # Log files (created automatically)
├── requirements.txt       # Project dependencies
├── setup.py              # Package setup
├── .env.example          # Environment variables template
└── .gitignore            # Git ignore rules

```

## Setup

1. **Install dependencies:**
   ```bash
   python3 -m pip install --user -r requirements.txt
   ```

2. **Set up environment variables (optional):**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

## Usage

Run the application:
```bash
python3 main.py
```

## Testing

Run tests:
```bash
python3 -m pytest tests/
```

Run tests with coverage:
```bash
python3 -m pytest --cov=src tests/
```

## Development

Install development dependencies:
```bash
python3 -m pip install --user -r requirements.txt
```

Format code:
```bash
python3 -m black src/ tests/
```

Lint code:
```bash
python3 -m flake8 src/ tests/
```

Type checking:
```bash
python3 -m mypy src/
```

## Features

- ✅ Modular project structure
- ✅ Configuration management
- ✅ Logging setup
- ✅ Unit tests
- ✅ Environment variables support
- ✅ Git ignore configured
- ✅ Package setup ready

## License

MIT License

---
Created by @Anilkumar701
