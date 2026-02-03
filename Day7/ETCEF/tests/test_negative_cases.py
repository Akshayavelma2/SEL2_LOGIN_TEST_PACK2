import pytest
from src.order_system import create_order, process_payment


@pytest.mark.negative
def test_invalid_order_amount():
    assert create_order(-100) is False


@pytest.mark.negative
def test_insufficient_balance():
    assert process_payment(500, 1000) is False