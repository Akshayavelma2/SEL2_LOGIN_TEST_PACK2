from src.hr_system import calculate_salary

def test_salary_without_experience():
    assert calculate_salary(50000,1)==50000

def test_salary_with_experience():
    assert calculate_salary(50000, 3)==55000