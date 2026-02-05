import pytest
import logging
from src.payment_engine import process_refund

def test_refund_success(long_test_start):
    logging.info("validating successful refund processing")
    transaction_success = True
    result = process_refund(transaction_success)
    assert result is True
def test_refund_failure(long_test_start):
    logging.info("validating refund failure due to unsuccessful transaction")
    transaction_success = False
    with pytest.raises(RuntimeError) as excinfo:
        process_refund(transaction_success)
    assert "Refund not allowed" in str(excinfo.value)