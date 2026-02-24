from src.clients.base_client import post,get,delete
def get_all_users():
    return get("users")
def get_user_by_id(user_id):
    return get(f"/users/{user_id}")  
def create_user(payload, token):
    return post("/users", payload=payload, token=token)
def delete_user(user_id, token):
    return delete(f"/users/{user_id}", token=token)