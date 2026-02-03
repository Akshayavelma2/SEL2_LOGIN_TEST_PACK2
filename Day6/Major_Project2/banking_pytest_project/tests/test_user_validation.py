from src.banking_rules import is_user_active 
def test_active_user(): 
    assert is_user_active(True) is True 
def test_inactive_user(): 
    assert is_user_active(False) is False