import allure
from tests.config import Config


class BasePage:
    """Base page object with common methods."""

    def __init__(self, page):
        self.page = page
        self.base_url = Config.BASE_URL

    def navigate(self, path=""):
        url = f"{self.base_url}{path}"
        self.page.goto(url)

    def get_title(self):
        return self.page.title()

    def screenshot(self, name="screenshot"):
        screenshot_bytes = self.page.screenshot(full_page=True)
        allure.attach(
            screenshot_bytes,
            name=name,
            attachment_type=allure.attachment_type.PNG,
        )

    def wait_for_selector(self, selector, timeout=None):
        self.page.wait_for_selector(
            selector, timeout=timeout or Config.DEFAULT_TIMEOUT
        )

    def click(self, selector):
        self.page.click(selector)

    def fill(self, selector, value):
        self.page.fill(selector, value)

    def get_text(self, selector):
        return self.page.text_content(selector)

    def is_visible(self, selector):
        return self.page.is_visible(selector)

    def select_option(self, selector, value):
        self.page.select_option(selector, value)
