from src.employee_system import has_access

def test_employee_access(employee):
    assert has_access(employee) is True