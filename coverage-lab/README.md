# Lab 07 – Code Coverage and Quality Metrics

Course: 192-211 Automated Software Testing  
International College, Siam University

## Learning objectives
- Install and run `pytest-cov`.
- Read terminal, missing-line, and HTML coverage reports.
- Add tests for uncovered code.
- Compare line coverage with branch coverage.
- Configure coverage thresholds and understand coverage limitations.

## Setup
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run the full test suite
```bash
pytest -v
```

## Coverage exercises
Basic report:
```bash
pytest --cov=shipping test_shipping.py
```
Show missing lines:
```bash
pytest --cov=shipping --cov-report=term-missing test_shipping.py
```
Generate an HTML report:
```bash
pytest --cov=shipping --cov-report=html test_shipping_complete.py
```
Open `htmlcov/index.html` in a browser to inspect covered and uncovered lines.

Run the complete shipping tests with the configured branch coverage:
```bash
pytest --cov=shipping --cov-report=term-missing test_shipping_complete.py
```

Compare weak and complete branch tests:
```bash
pytest --cov=access --cov-branch --cov-report=term-missing test_access_weak.py
pytest --cov=access --cov-branch --cov-report=term-missing test_access_complete.py
```

Enforce the configured minimum (80%):
```bash
pytest --cov=shipping --cov-fail-under=80 test_shipping_complete.py
```

## File guide
- `shipping.py`: shipping calculation and free-shipping eligibility logic.
- `test_shipping.py`: intentionally partial tests to demonstrate coverage gaps.
- `test_shipping_complete.py`: tests normal, express, invalid, heavy-weight, and free-shipping behavior.
- `access.py`: role/activity decision with multiple branches.
- `test_access_weak.py`: demonstrates that line coverage can miss branches.
- `test_access_complete.py`: exercises all four role/activity combinations.
- `utils.py`, `test_utils.py`: demonstrates `# pragma: no cover` on the script entry point.
- `test_misleading.py`: demonstrates that execution coverage does not prove correctness.
- `.coveragerc`: enables branch coverage, excludes test/venv files, and sets an 80% threshold.

## Important lesson
Line coverage checks whether a line ran. Branch coverage checks whether each decision path ran. Coverage measures execution, not correctness; meaningful assertions are still required. Do not chase 100% blindly—prioritize important logic.
