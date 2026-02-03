import pytest
from src.order_system import create_order, process_payment


@pytest.mark.regression
def test_multiple_order_values():
    assert create_order(100) is True
    assert create_order(2000) is True


@pytest.mark.regression
def test_payment_scenarios():
    assert process_payment(3000, 1000) is True
    assert process_payment(1000, 2000) is False