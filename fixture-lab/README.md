# Lab 04 – Fixtures and Test Data

Course: 192-211 Automated Software Testing

## Overview

This project contains the practical exercises for Lab 04. It demonstrates how pytest fixtures reduce repeated setup, manage cleanup, control fixture lifetime, share test data, and create customized test objects.

## Learning outcomes

- Create and use pytest fixtures.
- Run setup and teardown code with `yield`.
- Control fixture scope: function, class, module, and session.
- Share fixtures across test files with `conftest.py`.
- Build factory fixtures that create customized objects.

## Project files

| File | Purpose |
|---|---|
| `bank.py` | BankAccount class used in the examples |
| `test_before.py` | Demonstrates repeated setup without fixtures |
| `test_after.py` | Reuses an account fixture |
| `test_teardown.py` | Creates and removes a temporary file using `yield` |
| `test_db_style.py` | Demonstrates database-style setup and teardown |
| `test_scope.py` | Compares function and module fixture scopes |
| `test_session.py` | Demonstrates a session-scoped fixture |
| `conftest.py` | Defines fixtures shared by test files |
| `test_shared_a.py` | Uses shared account fixtures |
| `test_shared_b.py` | Uses shared user and account fixtures |
| `test_factory.py` | Creates accounts with different balances |
| `test_factory_advanced.py` | Creates users with defaults and tracks created users |

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

On Windows PowerShell, activate the environment with:

```powershell
venv\Scripts\Activate.ps1
```

## Run the tests

Run all tests:

```bash
pytest -v
```

Observe fixture setup and teardown messages:

```bash
pytest test_teardown.py -v -s
```

Observe fixture scope behavior:

```bash
pytest test_scope.py -v -s
```

Run the shared-fixture examples:

```bash
pytest test_shared_a.py test_shared_b.py -v
```

## Key concepts

- `@pytest.fixture`: defines reusable test setup.
- `yield`: provides the fixture value and then runs teardown code after the test.
- `scope`: controls how often a fixture is created (`function` is the default).
- `conftest.py`: makes fixtures available to tests in its directory tree without importing them.
- Factory fixture: returns a function so a test can create objects with different parameters.

## Expected result

All included tests should pass. The `test_before.py` file is intentionally included to compare repeated setup with fixture-based setup.
