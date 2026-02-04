import pytest

@pytest.fixture
def user_session():
    # --- SETUP SECTION ---
    print("\n[SETUP] Connecting to User Database...")
    print("[SETUP] Creating Temporary Test User...")
    
    # This is the "Data Type" (Dictionary) we pass to the test
    temp_user = {"name": "QA_User_01", "age": 25, "role": "Editor"}
    
    yield temp_user  # <--- The test runs while code "pauses" here
    
    # --- TEARDOWN SECTION ---
    print("\n[TEARDOWN] Deleting Temporary Test User...")
    print("[TEARDOWN] Closing Database Connection...")
    print("[TEARDOWN] Done.")


    @pytest.fixture
def admin_session():
    # --- SETUP SECTION ---
    print("\n[SETUP] Connecting to User Database...")
    print("[SETUP] Creating Temporary ADMIN User...")

    temp_user = {
        "name": "QA_Admin_01",
        "age": 30,
        "role": "Admin"
    }

    yield temp_user

    # --- TEARDOWN SECTION ---
    print("\n[TEARDOWN] Deleting Temporary ADMIN User...")
    print("[TEARDOWN] Closing Database Connection...")
    print("[TEARDOWN] Done.")