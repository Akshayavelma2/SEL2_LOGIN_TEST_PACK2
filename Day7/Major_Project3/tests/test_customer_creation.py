import pytest
from src.customer_system import create_customer


def test_create_customer_returns_dict():
    customer = create_customer("Akshaya")
    assert isinstance(customer, dict)


def test_create_customer_sets_name_correctly():
    customer = create_customer("Akshaya")
    assert customer["name"] == "Akshaya"


def test_create_customer_default_status_active():
    customer = create_customer("Akshaya")
    assert customer["account_status"] == "active"


def test_create_customer_default_balance_1000():
    customer = create_customer("Akshaya")
    assert customer["balance"] == 1000


@pytest.mark.parametrize("name", ["A", "User1", "Komuraiah Dasari", ""])
def test_create_customer_allows_various_names(name):
    customer = create_customer(name)
    assert customer["name"] == name
