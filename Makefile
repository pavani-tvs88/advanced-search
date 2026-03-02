# Makefile for advanced-search project

# Default target
.PHONY: help
help:
	@echo "Available targets:"
	@echo "  install   - install python dependencies into current environment"
	@echo "  run       - run the similarity_books.py script"
	@echo "  clean     - remove __pycache__ directories"
	@echo "  lint      - run a basic linter (flake8) if available"

install:
	@echo "Installing requirements..."
	@pip install -r requirements.txt

run:
	@echo "Executing similarity_books.py..."
	@python similarity_books.py

clean:
	@echo "Cleaning up" && \
	find . -type d -name "__pycache__" -exec rm -rf {} +

lint:
	@if command -v flake8 >/dev/null 2>&1; then \
		flake8 *.py; \
	else \
		echo "flake8 not installed; skipping"; \
	fi
