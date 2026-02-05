def process_payment(balance, amount):
    if amount <= 0:
        raise ValueError("Invalid payment amount")
    if balance < amount:
        return False
    return True

def process_refund(transaction_success):
    if not transaction_success:
        raise RuntimeError("Refund not allowed")
    return True