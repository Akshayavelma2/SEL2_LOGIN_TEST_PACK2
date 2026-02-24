import pytest
from src.fixtures.auth_fixtures import get_admin_token
@pytest.fixture(scope="session")
def admin_token():
    return get_admin_token()