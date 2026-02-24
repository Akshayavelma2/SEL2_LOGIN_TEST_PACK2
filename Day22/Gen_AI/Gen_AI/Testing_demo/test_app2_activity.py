import pytest
from app2 import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    app.config["WTF_CSRF_ENABLED"] = False
    with app.test_client() as client:
        yield client


# ==========================================
# Activity 1 — Home Page Loads
# ==========================================
def test_home_status_code(client):
    response = client.get("/")
    assert response.status_code == 200


# ==========================================
# Activity 2 — GET Returns HTML + Heading
# ==========================================
def test_home_contains_heading(client):
    response = client.get("/")
    
    assert response.mimetype == "text/html"
    assert b"Hello" in response.data or b"<form" in response.data


# ==========================================
# Activity 3 — POST Request Works
# ==========================================
def test_post_form_success(client):
    form_data = {"name": "John"}
    response = client.post("/", data=form_data)

    assert response.status_code == 200


# ==========================================
# Activity 4 — Greeting Appears
# ==========================================
def test_greeting_after_submit(client):
    response = client.post("/", data={"name": "John"})
    
    assert b"Hello John" in response.data


# ==========================================
# Activity 5 — Multiple Name Inputs
# ==========================================
def test_multiple_users(client):
    names = ["Asha", "David", "Maria"]

    for name in names:
        response = client.post("/", data={"name": name})
        assert f"Hello {name}".encode() in response.data


# ==========================================
# Activity 6 — Empty Name Handling
# ==========================================
def test_empty_input_handling(client):
    response = client.post("/", data={"name": ""})
    
    assert response.status_code == 200
    assert b"Hello" in response.data


# ==========================================
# Activity 7 — Invalid HTTP Method
# ==========================================
def test_delete_method_not_allowed(client):
    response = client.delete("/")
    
    assert response.status_code == 405


# ==========================================
# Activity 8 — Content-Type Validation
# ==========================================
def test_response_is_html(client):
    response = client.get("/")
    
    assert "text/html" in response.headers["Content-Type"]


# ==========================================
# Activity 9 — Stability Test
# ==========================================
def test_consistent_responses(client):
    first_response = client.get("/").data

    for _ in range(3):
        response = client.get("/")
        assert response.data == first_response