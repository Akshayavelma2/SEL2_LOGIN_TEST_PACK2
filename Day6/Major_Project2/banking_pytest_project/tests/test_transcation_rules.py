from src.banking_rules import validate_transaction 
def test_valid_transaction(): 

    assert validate_transaction(1000) is True 
def test_zero_transaction(): 
    assert validate_transaction(0) is False 
def test_negative_transaction(): 
    assert validate_transaction(-500) is False 
def test_transaction_limit_exceeded(): 
    assert validate_transaction(60000) is False