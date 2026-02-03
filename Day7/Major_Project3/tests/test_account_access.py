import pytest
from src.customer_system import create_customer, has_account_access, suspend_account, close_account


def test_active_customer_has_access():
    customer = create_customer("Akshaya")
    assert has_account_access(customer) is True


def test_suspended_customer_has_no_access():
    customer = create_customer("Akshaya")
    suspend_account(customer)
    assert has_account_access(customer) is False


def test_closed_customer_has_no_access():
    customer = create_customer("Akshaya")
    close_account(customer)
    assert has_account_access(customer) is False


@pytest.mark.parametrize("status, expected", [
    ("active", True),
    ("suspended", False),
    ("closed", False),
    ("random", False),
    ("", False),
])
def test_access_based_on_account_status_value(status, expected):
    customer = create_customer("Akshaya")
    customer["account_status"] = status
    assert has_account_access(customer) is expected
