def validate_employee_age(age):
    if age < 18:
        return False
    return True


def calculate_salary(base_salary, years_experience):
    if years_experience < 2:
        return base_salary
    return base_salary + (base_salary * 0.10)


def is_bonus_eligible(performance_rating):
    return performance_rating >= 4


def calculate_tax(salary):
    if salary <= 500000:
        return 0
    return salary * 0.10


def is_leave_eligible(days_worked):
    return days_worked >= 240
