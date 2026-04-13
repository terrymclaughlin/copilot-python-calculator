---
name: copilot-instructions
description: "Use when: working on calculator.py, test_calculator.py, or any Python code in this project. Applies essential context for development in the Python calculator workspace."
applyTo: ["**/*.py"]
---

# Python Calculator Workspace Instructions

## Project Overview

This is a simple command-line calculator written in Python. The project demonstrates core calculator operations (add, subtract, multiply, divide) with input validation, error handling, and comprehensive test coverage using pytest.

**Repository structure:**
- `calculator.py` — Main module with calculator functions and CLI interface
- `test_calculator.py` — Pytest test suite
- `.venv/` — Python virtual environment (Python venv)

## Code Organization & Conventions

### Modules & Functions

**calculator.py:**
- `_validate(a, b)` — Internal helper that enforces numeric type validation for all operations
- `add(a, b)`, `subtract(a, b)`, `multiply(a, b)`, `divide(a, b)` — Core operation functions
- `OPERATIONS` — Dictionary mapping operation names to functions
- `main()` — CLI entry point using argparse for argument parsing

**test_calculator.py:**
- Test functions follow `test_<operation>()` naming convention
- Uses `pytest.raises()` context manager for exception testing
- Tests cover both happy paths and edge cases (zero values, negative numbers, division by zero)

### Key Patterns

**Input Validation:**
- All operations validate inputs via `_validate()` before computation
- Raises `TypeError` if arguments are not numeric (int or float)
- Raises `ZeroDivisionError` if division by zero is attempted

**CLI Interface:**
- Uses `argparse.ArgumentParser` for argument parsing
- Accepts three positional arguments: `operation`, `a` (first number), `b` (second number)
- Example usage: `python calculator.py add 5 3`

**Error Handling:**
- Operations raise exceptions; `main()` catches and logs to stderr, then exits with code 1
- Standard output is reserved for successful results

## Building & Testing

### Virtual Environment

The project uses Python venv. Activate with:
```bash
source .venv/bin/activate
```

### Running Tests

Run all tests:
```bash
pytest test_calculator.py
```

Run with verbose output:
```bash
pytest -v test_calculator.py
```

### Running the Calculator

```bash
# Run a calculation
python calculator.py add 5 3

# Run with error handling
python calculator.py divide 10 2
```

### Adding Tests

When adding new features:
- Test both success cases and error cases
- Use `pytest.raises()` for exception testing
- Follow naming convention: `test_<feature_name>()`
- Include edge cases (zero, negative numbers, boundary values)

## Development Environment

**Python version:** 3.x (check with `python --version`)

**Dependencies:** 
- pytest (for testing)
- Native standard library: argparse, sys

**Virtual environment location:** `.venv/`

## Common Tasks

**Add a new operation:**
1. Implement the function (e.g., `power(a, b)`) and add input validation via `_validate()`
2. Add entry to `OPERATIONS` dictionary
3. Write tests in `test_calculator.py` covering success and error cases
4. Test via CLI: `python calculator.py power 2 3`

**Fix a bug:**
1. Write a failing test that reproduces the bug
2. Run tests to confirm failure
3. Fix the implementation in `calculator.py`
4. Run tests again to verify the fix

**Improve error messages:**
- Modify error handling in `main()` or add validation logic in operation functions
- Test error cases via CLI and pytest
