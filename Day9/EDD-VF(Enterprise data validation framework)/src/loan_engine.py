def is_age_eligible(age):
    return 21 <= age <= 60


def is_income_eligible(monthly_income):
    return monthly_income >= 25000


def is_loan_amount_valid(amount):
    return amount <= 500000


def is_loan_eligible(age, income, amount):
    if not is_age_eligible(age):
        return False
    if not is_income_eligible(income):
        return False
    if not is_loan_amount_valid(amount):
        return False
    return True