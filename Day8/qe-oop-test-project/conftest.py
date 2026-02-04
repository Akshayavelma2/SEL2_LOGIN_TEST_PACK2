import pytest

@pytest.fixture
def admin_user():
    return {
        "name": "QA_Admin",
        "age": 30,
        "role": "Admin"
    }
