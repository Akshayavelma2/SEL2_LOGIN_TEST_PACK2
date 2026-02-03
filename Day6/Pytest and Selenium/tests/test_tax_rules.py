from src.hr_system import is_bonus_eligible


def test_bonus_eligible_employee():
    assert is_bonus_eligible(4) is True


def test_bonus_not_eligible_employee():
    assert is_bonus_eligible(3) is False