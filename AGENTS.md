# AGENTS.md

A small Python package, `units`, with conversions in `src/units/convert.py` and their tests
in `tests/test_convert.py`.

## Commands

1. `make check` installs from the lock file, runs `ruff check`, `ruff format --check` and
   `pytest`. It is what CI runs.
2. `uv run ruff format .` reformats the code.

## Conventions

1. One function per conversion, named `to_<target unit>`, taking the value to convert.
2. Every result is rounded to two decimals.
3. Every function has a test in `tests/test_convert.py` named `test_<function>`.

## Review focus

1. A wrong conversion constant is the main risk: check each constant against its unit.
2. A new function needs a test that asserts a known value.
