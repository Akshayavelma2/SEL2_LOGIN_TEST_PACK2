import pytest
import random
from src.clients.users_client import create_user


@pytest.mark.parametrize("name, age, role", [
    ("Alice", 25, "user"),
    ("Bob", 30, "user"),
    ("Charlie", 28, "user"),
])
def test_create_multiple_users(admin_token, name, age, role):

    payload = {
        "name": name,
        "email": f"{name.lower()}{random.randint(1000,9999)}@example.com",
        "age": age,
        "role": role
    }

    response = create_user(payload, admin_token)

    assert response.status_code == 201
    assert response.json()["status"] == "success"