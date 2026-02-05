import pytest
from src.loan_engine import is_loan_amount_valid

@pytest.mark.parametrize(
    "loan, expected",
    [
    (250000, True),
    (28000, True),
    (30000, True),
    (60000, True),
    (610000, False),
    (35000, True),
    (650000, False),
    (1000000, False),
    (0,True),
    (1100000,False)
    ]
)

def test_loan_amount_valid(loan, expected):
    assert is_loan_amount_valid(loan) == expected