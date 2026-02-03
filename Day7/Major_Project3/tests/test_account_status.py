import pytest
from src.customer_system import create_customer, suspend_account, close_account


def test_suspend_account_sets_status_suspended():
    customer = create_customer("Akshaya")
    suspend_account(customer)
    assert customer["account_status"] == "suspended"


def test_close_account_sets_status_closed():
    customer = create_customer("Akshaya")
    close_account(customer)
    assert customer["account_status"] == "closed"


def test_suspend_account_returns_same_customer_object():
    customer = create_customer("Akshaya")
    returned = suspend_account(customer)
    assert returned is customer  # same object (mutated)


def test_close_account_returns_same_customer_object():
    customer = create_customer("Akshaya")
    returned = close_account(customer)
    assert returned is customer  # same object (mutated)


def test_suspend_then_close_final_status_closed():
    customer = create_customer("Akshaya")
    suspend_account(customer)
    close_account(customer)
    assert customer["account_status"] == "closed"
