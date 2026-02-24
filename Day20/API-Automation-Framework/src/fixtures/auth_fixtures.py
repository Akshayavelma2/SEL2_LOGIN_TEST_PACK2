from src.clients.auth_client import login

def get_admin_token():
    response = login("admin@example.com", "admin123")

    # Optional: check login success
    assert response.status_code == 200
    data = response.json()
    token = data["data"]["token"]
    print(f"Admin token: {token}")
    return token