def create_order(amount):
    if amount<=0:
        return False
    return True

def process_payment(balance, amount):
    if balance< amount:
        return False
    return True

def generate_invoice(order_created):
    return order_created is True