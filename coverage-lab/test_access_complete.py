import pytest
from access import check_access

@pytest.mark.parametrize("role,active,expected", [
    ("admin", True, "granted"),
    ("admin", False, "denied"),
    ("user", True, "denied"),
    ("user", False, "denied"),
])
def test_all_access_branches(role, active, expected):
    assert check_access(role, active) == expected
