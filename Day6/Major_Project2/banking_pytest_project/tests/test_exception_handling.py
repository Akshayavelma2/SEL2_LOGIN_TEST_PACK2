from src.banking_rules import safe_divide 
def test_safe_divide_valid(): 
    assert safe_divide(10, 2) == 5 
def test_safe_divide_by_zero(): 
    assert safe_divide(10, 0) is None