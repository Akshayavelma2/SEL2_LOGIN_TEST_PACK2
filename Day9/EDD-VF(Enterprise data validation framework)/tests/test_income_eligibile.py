import pytest
from src.loan_engine import is_income_eligible

@pytest.mark.parametrize(
    "income, expected",
    [
    (25500, True),
    (28000, True),
    (30000, True),
    (60000, True),
    (6100, False),
    (35000, True),
    (6000, False),
    (1000, False),
    (0,False),
    (-1,False)
    ]
)

def test_is_income_eligible(income, expected):
    assert is_income_eligible(income) == expected