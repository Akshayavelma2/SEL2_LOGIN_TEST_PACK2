from src.hr_system import is_bonus_eligible 
def test_bonus_eligibility_high_rating():
    assert is_bonus_eligible(5) == True
def test_bonus_eligibility_low_rating():
    assert is_bonus_eligible(3) == False
def test_bonus_eligibility_boundary():
    assert is_bonus_eligible(4) == True