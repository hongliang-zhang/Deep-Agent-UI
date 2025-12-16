PYTHON ?= python

.PHONY: test lint fmt

test:
	uv run pytest -q tests

lint:
	uv run ruff check

fmt:
	uv run ruff format
