# Lab 05 – Parameterized and Data-Driven Testing

Course: 192-211 Automated Software Testing  
Instructor: Duong Vu Xuan Quynh  
International College, Siam University

## Learning objectives
- Parameterize tests with individual values and input/expected-value tuples.
- Use stacked decorators for cross-product combinations.
- Give test cases readable IDs and mark an expected failure with `pytest.param`.
- Parameterize fixtures for shared environment variants.
- Load test cases from external JSON and CSV files.

## Setup
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Run all exercises
```bash
pytest -v
```

Show fixture setup/teardown messages:
```bash
pytest test_browsers.py -v -s
```

## Exercise map
- `test_param.py`, `test_factorial.py`: basic parameterization.
- `test_multi.py`: stacked parameters (3 × 2 = 6 independent cases).
- `test_discount.py`: selected scenarios and invalid input cases.
- `test_default_ids.py`, `test_custom_ids.py`, `test_param_ids.py`: readable case IDs.
- `test_param_marks.py`: expected failure (`XFAIL`) example.
- `test_param_fixture.py`, `test_browsers.py`: parametrized fixtures.
- `test_data_driven.py` + `test_cases.json`: JSON-driven cases.
- `test_csv_driven.py` + `logins.csv`: CSV-driven login validation.

## Main takeaway
Use inline `@pytest.mark.parametrize` for a small set of input/output cases, stacked decorators when every combination is intended, parametrized fixtures for shared environment variants, and external CSV/JSON when data should be managed separately from test code.
