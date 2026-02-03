from src.employee_system import create_employee

def test_employee_created(employee):
    assert employee["name"] == "Akshaya"
    assert employee["status"] == "active"