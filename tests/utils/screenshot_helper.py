import allure


def take_screenshot(page, name="screenshot"):
    """Take a screenshot and attach to allure report."""
    screenshot = page.screenshot(full_page=True)
    allure.attach(
        screenshot,
        name=name,
        attachment_type=allure.attachment_type.PNG,
    )


def capture_failure(page, test_name):
    """Capture screenshot and console logs on failure."""
    take_screenshot(page, f"failure_{test_name}")
    # Capture console logs if available
    try:
        logs = page.evaluate("() => JSON.stringify(window.__console_logs || [])")
        if logs and logs != "[]":
            allure.attach(
                logs,
                name=f"console_logs_{test_name}",
                attachment_type=allure.attachment_type.JSON,
            )
    except Exception:
        pass
