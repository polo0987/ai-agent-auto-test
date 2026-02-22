import allure
from tests.pages.base_page import BasePage


class LoginPage(BasePage):
    """Page object for the login page."""

    PATH = "/login"

    # Selectors
    TITLE = "#login-title"
    USERNAME_INPUT = "#username"
    PASSWORD_INPUT = "#password"
    LOGIN_BUTTON = "#btn-login"
    ERROR_MESSAGE = "#login-error"

    def navigate(self, path=None):
        super().navigate(self.PATH)

    @allure.step("Login with username={username}")
    def login(self, username, password):
        self.navigate()
        self.fill(self.USERNAME_INPUT, username)
        self.fill(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def get_error_message(self):
        if self.is_visible(self.ERROR_MESSAGE):
            return self.get_text(self.ERROR_MESSAGE)
        return None

    def get_login_title(self):
        return self.get_text(self.TITLE)
