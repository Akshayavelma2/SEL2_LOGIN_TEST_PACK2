from src.clients.base_client import post

def login(email, password):
    payload = {
        "email": email,
        "password": password
    }
    return post("/login", payload)