def create_customer(name):
    return {
        "name": name,
        "account_status": "active",
        "balance": 1000
    }


def has_account_access(customer):
    return customer["account_status"] == "active"


def suspend_account(customer):
    customer["account_status"] = "suspended"
    return customer


def close_account(customer):
    customer["account_status"] = "closed"
    return customer
