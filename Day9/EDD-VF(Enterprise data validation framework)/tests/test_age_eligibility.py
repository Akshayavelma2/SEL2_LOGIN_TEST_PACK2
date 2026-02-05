import pytest
from src.loan_engine import is_age_eligible

@pytest.mark.parametrize(
    "age, expected",
    [
    (20, False),
    (21, True),
    (30, True),
    (60, True),
    (61, False),
    (35, True),
    (63, False),
    (61, False),
    (0,False),
    (-1,False)
    ]
)

def test_is_age_eligible(age, expected):
    assert is_age_eligible(age) == expected