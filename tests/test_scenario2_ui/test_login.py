import allure
import pytest
from tests.pages.login_page import LoginPage
from tests.pages.task_list_page import TaskListPage
from tests.config import Config
from tests.utils.screenshot_helper import take_screenshot


@allure.epic("Task Manager")
@allure.feature("User Authentication")
class TestLogin:

    @allure.story("Login")
    @allure.title("TC001 - Login with correct credentials")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    @pytest.mark.scenario2
    def test_login_success(self, page):
        login_page = LoginPage(page)
        login_page.login(Config.ADMIN_USERNAME, Config.ADMIN_PASSWORD)
        page.wait_for_url("**/tasks")

        task_list = TaskListPage(page)
        assert "Task List" in task_list.get_page_title()
        username_text = task_list.get_username_display()
        assert Config.ADMIN_USERNAME in username_text
        assert task_list.is_visible(task_list.BTN_LOGOUT)
        take_screenshot(page, "TC001_login_success")

    @allure.story("Login")
    @allure.title("TC002 - Login with wrong password")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.scenario2
    def test_login_wrong_password(self, page):
        login_page = LoginPage(page)
        login_page.login(Config.ADMIN_USERNAME, "wrong123")

        error = login_page.get_error_message()
        assert error is not None
        assert "Invalid username or password" in error
        assert "/login" in page.url
        take_screenshot(page, "TC002_wrong_password")

    @allure.story("Login")
    @allure.title("TC003 - Login with wrong username")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.scenario2
    def test_login_wrong_username(self, page):
        login_page = LoginPage(page)
        login_page.login("wronguser", Config.ADMIN_PASSWORD)

        error = login_page.get_error_message()
        assert error is not None
        assert "Invalid username or password" in error
        take_screenshot(page, "TC003_wrong_username")

    @allure.story("Login")
    @allure.title("TC004 - Cannot submit with empty fields")
    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.scenario2
    def test_login_empty_fields(self, page):
        login_page = LoginPage(page)
        login_page.navigate()

        # Click login without filling anything
        login_page.click(login_page.LOGIN_BUTTON)

        # Should stay on login page (HTML5 validation prevents submit)
        assert "/login" in page.url
        take_screenshot(page, "TC004_empty_fields")


@allure.epic("Task Manager")
@allure.feature("User Authentication")
class TestLogout:

    @allure.story("Logout")
    @allure.title("TC005 - Logout successfully")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    @pytest.mark.scenario2
    def test_logout(self, logged_in_page):
        task_list = TaskListPage(logged_in_page)
        task_list.click_logout()

        logged_in_page.wait_for_url("**/login")
        assert "/login" in logged_in_page.url
        take_screenshot(logged_in_page, "TC005_logout_success")
