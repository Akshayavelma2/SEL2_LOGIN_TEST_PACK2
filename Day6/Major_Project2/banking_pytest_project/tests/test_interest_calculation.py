from src.banking_rules import calculate_interest 
def test_interest_applicable(): 
    assert calculate_interest(2000) == 100.0 
def test_interest_not_applicable(): 
    assert calculate_interest(500) == 0