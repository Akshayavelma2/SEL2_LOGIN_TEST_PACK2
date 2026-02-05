import pytest
import logging
from src.payment_engine import process_payment

def test_insufficient_funds(long_test_start):
    logging.info("validating payment failure due to insufficient funds")
    balance = 500
    amount = 1000
    result = process_payment(balance, amount)
    assert result is False

def test_invalid_payment_amount(long_test_start):
    logging.info("validating payment failure due to invalid amount")
    balance = 5000
    amount = -100
    with pytest.raises(ValueError) as excinfo:
        process_payment(balance, amount)
    assert "Invalid payment amount" in str(excinfo.value)