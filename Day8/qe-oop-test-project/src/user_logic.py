def process_user_login(user):
    if user["role"] in ["Editor", "Admin"]:
        return True
    return False
