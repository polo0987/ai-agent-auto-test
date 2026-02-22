import allure
from tests.pages.base_page import BasePage


class TaskCreatePage(BasePage):
    """Page object for the task create page."""

    PATH = "/tasks/create"

    # Selectors
    PAGE_TITLE = "#page-title"
    TASK_NAME = "#task-name"
    NAME_ERROR = "#name-error"
    TASK_DESCRIPTION = "#task-description"
    TASK_PRIORITY = "#task-priority"
    TASK_DUE_DATE = "#task-due-date"
    BTN_SUBMIT = "#btn-submit"
    BTN_CANCEL = "#btn-cancel"

    def navigate(self, path=None):
        super().navigate(self.PATH)

    @allure.step("Create task: name={name}")
    def create_task(self, name, description="", priority="medium",
                    due_date=""):
        self.fill(self.TASK_NAME, name)
        if description:
            self.fill(self.TASK_DESCRIPTION, description)
        if priority != "medium":
            self.select_option(self.TASK_PRIORITY, priority)
        if due_date:
            self.fill(self.TASK_DUE_DATE, due_date)
        self.click(self.BTN_SUBMIT)

    def get_name_error(self):
        if self.is_visible(self.NAME_ERROR):
            return self.get_text(self.NAME_ERROR)
        return None

    @allure.step("Click cancel button")
    def click_cancel(self):
        self.click(self.BTN_CANCEL)

    def get_page_title(self):
        return self.get_text(self.PAGE_TITLE)
