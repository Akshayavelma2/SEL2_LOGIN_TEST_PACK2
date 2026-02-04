import pytest
from src.user_logic import process_user_login
def test_admin_login_access(user_session):
        print(f"--- Running Test with user: {user_session['name']} ---")
        is_logged_in = process_user_login(user_session)
        assert is_logged_in is True