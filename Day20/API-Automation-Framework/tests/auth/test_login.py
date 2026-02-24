from src.clients.auth_client import login
import requests

def test_admin_token_generation(admin_token):
    assert admin_token is not None