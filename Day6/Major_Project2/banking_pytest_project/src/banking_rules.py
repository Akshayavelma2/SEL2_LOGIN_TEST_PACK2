def is_user_active(is_active): 
    return is_active is True 
def is_account_eligible(balance): 
    return balance >= 1000 
 
 
def validate_transaction(amount): 
    if amount <= 0: 
        return False 
    if amount > 50000: 
        return False 
    return True 
 
 
def calculate_interest(balance): 
    if balance < 1000: 
        return 0 
    return balance * 0.05 
 
 
def safe_divide(a, b): 
    try: 
        return a / b 
    except ZeroDivisionError: 
        return None