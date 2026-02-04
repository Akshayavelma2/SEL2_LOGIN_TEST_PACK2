from src.base_test import BaseTest
from src.login_page import LoginPage
from src.user_logic import process_user_login

class TestAdminLogin(BaseTest):

    def test_admin_login_access(self, admin_user):
        self.setup()

        # OBJECT creation
        login_page = LoginPage()

        # Action
        login_page.login(admin_user)

        # Assertion
        result = process_user_login(admin_user)
        assert result is True

        self.teardown()