import pytest
import logging
from src.payment_engine import process_payment

@pytest.mark.smoke
def test_successful_payment():
    logging.info("validating successful payment processing")
    balance = 5000
    amount = 1000
    result = process_payment(balance, amount)
    assert result is True