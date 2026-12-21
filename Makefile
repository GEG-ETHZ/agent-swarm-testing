.PHONY: check

check:
	uv sync --locked
	uv run ruff check .
	uv run ruff format --check .
	uv run pytest -q
