from src.customer_system import create_customer, suspend_account, close_account, has_account_access


def test_balance_remains_unchanged_after_suspend():
    customer = create_customer("Akshaya")
    before_balance = customer["balance"]

    suspend_account(customer)

    assert customer["balance"] == before_balance


def test_balance_remains_unchanged_after_close():
    customer = create_customer("Akshaya")
    before_balance = customer["balance"]

    close_account(customer)

    assert customer["balance"] == before_balance


def test_closed_customer_access_denied_and_status_closed():
    customer = create_customer("Akshaya")
    close_account(customer)

    assert customer["account_status"] == "closed"
    assert has_account_access(customer) is False


def test_suspended_customer_access_denied_and_status_suspended():
    customer = create_customer("Akshaya")
    suspend_account(customer)

    assert customer["account_status"] == "suspended"
    assert has_account_access(customer) is False


def test_customer_keys_still_exist_after_status_changes():
    customer = create_customer("Akshaya")
    suspend_account(customer)

    assert "name" in customer
    assert "account_status" in customer
    assert "balance" in customer

    close_account(customer)

    assert "name" in customer
    assert "account_status" in customer
    assert "balance" in customer
