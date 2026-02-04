import pytest
from src.user_logic import process_user_login

def test_editor_login_access(user_session):
    """
    1. Pytest runs SETUP from conftest.py
    2. 'user_session' is passed here as the dictionary
    """
    print(f"--- Running Test with user: {user_session['name']} ---")
    
    # STEP A4: Function call
    is_logged_in = process_user_login(user_session)
    
    # Assertion (Boolean Data Type)
    assert is_logged_in is True
    
    # 3. Once this function finishes, Pytest runs TEARDOWN