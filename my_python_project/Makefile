.PHONY: help install test format lint type-check clean run

help:
	@echo "Available commands:"
	@echo "  make install      - Install dependencies"
	@echo "  make test         - Run tests with coverage"
	@echo "  make format       - Format code with Black"
	@echo "  make lint         - Lint code with flake8"
	@echo "  make type-check   - Run type checking with mypy"
	@echo "  make clean        - Remove build artifacts"
	@echo "  make run          - Run the application"

install:
	pip install --upgrade pip
	pip install -r requirements.txt
	pip install -e .

test:
	pytest --cov=src/my_python_project --cov-report=term-missing --cov-report=html

format:
	black src/ tests/

lint:
	flake8 src/ tests/

type-check:
	mypy src/

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/
	rm -rf htmlcov/
	rm -rf .coverage
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

run:
	python -m my_python_project.main
