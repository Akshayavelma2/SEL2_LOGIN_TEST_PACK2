from src.banking_rules import is_account_eligible 
def test_account_eligible(): 
    assert is_account_eligible(1500) is True 
def test_account_not_eligible(): 
    assert is_account_eligible(500) is False 
def test_account_boundary(): 
    assert is_account_eligible(1000) is True