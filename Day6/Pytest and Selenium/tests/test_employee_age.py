
from src.hr_system import validate_employee_age
def test_validate_employee_age():
    assert validate_employee_age(25) is True



def test_employee_age_underage():
    assert validate_employee_age(16) is False


def test_employee_age_boundary():
    assert validate_employee_age(18) is True