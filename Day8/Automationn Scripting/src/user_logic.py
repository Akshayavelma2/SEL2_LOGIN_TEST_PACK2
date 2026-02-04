def process_user_login(user_data):
    allowed=["Admin","Editor"]


    if user_data["role"] in allowed:
        return True
    return False