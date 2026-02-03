import pytest
from src.employee_system import create_employee,has_access, deactivate_employee

@pytest.fixture(scope="module")
def employee():
    print("\n[SETUP] creating employee")
    emp=create_employee("Akshaya")
    yield emp
    print("\n[TEARDOWN] deactivating employee")
    deactivate_employee(emp)