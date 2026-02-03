import pytest
from src.order_system import create_order, process_payment, generate_invoice


@pytest.mark.smoke
def test_order_smoke_flow():
    order = create_order(1000)
    assert order is True

    payment = process_payment(5000, 1000)
    assert payment is True

    invoice = generate_invoice(order)
    assert invoice is True