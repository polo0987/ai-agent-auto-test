import pytest
import allure
from playwright.sync_api import sync_playwright
from tests.config import Config


@pytest.fixture(scope="session")
def browser_context_args():
    return {
        "viewport": {
            "width": Config.VIEWPORT_WIDTH,
            "height": Config.VIEWPORT_HEIGHT,
        },
        "ignore_https_errors": True,
    }


@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope="session")
def browser(playwright_instance):
    browser = playwright_instance.chromium.launch(
        headless=Config.HEADLESS,
        slow_mo=Config.SLOW_MO,
    )
    yield browser
    browser.close()


@pytest.fixture
def context(browser):
    context = browser.new_context(
        viewport={
            "width": Config.VIEWPORT_WIDTH,
            "height": Config.VIEWPORT_HEIGHT,
        },
    )
    context.set_default_timeout(Config.DEFAULT_TIMEOUT)
    context.set_default_navigation_timeout(Config.NAVIGATION_TIMEOUT)
    yield context
    context.close()


@pytest.fixture
def page(context):
    page = context.new_page()
    yield page
    page.close()


@pytest.fixture
def logged_in_page(page):
    """Provide a page that is already logged in as admin."""
    page.goto(f"{Config.BASE_URL}/login")
    page.fill("#username", Config.ADMIN_USERNAME)
    page.fill("#password", Config.ADMIN_PASSWORD)
    page.click("#btn-login")
    page.wait_for_url("**/tasks")
    return page


@pytest.fixture
def api_base_url():
    return Config.API_BASE_URL


def take_screenshot(page, name):
    """Take a screenshot and attach to allure report."""
    screenshot = page.screenshot(full_page=True)
    allure.attach(
        screenshot,
        name=name,
        attachment_type=allure.attachment_type.PNG,
    )


@pytest.fixture(autouse=True)
def screenshot_on_failure(request, page):
    """Automatically capture screenshot on test failure."""
    yield
    if request.node.rep_call and request.node.rep_call.failed:
        take_screenshot(page, f"failure_{request.node.name}")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):  # noqa: F811
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)
