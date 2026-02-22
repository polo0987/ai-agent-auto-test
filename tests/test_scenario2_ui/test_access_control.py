import allure
import pytest
from tests.config import Config
from tests.utils.screenshot_helper import take_screenshot


@allure.epic("Task Manager")
@allure.feature("Access Control")
class TestAccessControl:

    @allure.story("Unauthenticated Access")
    @allure.title("TC025 - Redirect to login when not authenticated")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.scenario2
    def test_redirect_to_login(self, page):
        page.goto(f"{Config.BASE_URL}/tasks")
        page.wait_for_url("**/login")
        assert "/login" in page.url
        take_screenshot(page, "TC025_redirect_to_login")
