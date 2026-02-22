import allure
from tests.pages.base_page import BasePage


class TaskEditPage(BasePage):
    """Page object for the task edit page."""

    # Selectors
    PAGE_TITLE = "#page-title"
    TASK_NAME = "#task-name"
    NAME_ERROR = "#name-error"
    TASK_DESCRIPTION = "#task-description"
    TASK_STATUS = "#task-status"
    TASK_PRIORITY = "#task-priority"
    TASK_DUE_DATE = "#task-due-date"
    BTN_SUBMIT = "#btn-submit"
    BTN_CANCEL = "#btn-cancel"

    def navigate_to_edit(self, task_id):
        super().navigate(f"/tasks/{task_id}/edit")

    @allure.step("Update task: name={name}")
    def update_task(self, name=None, description=None, status=None,
                    priority=None, due_date=None):
        if name is not None:
            self.page.fill(self.TASK_NAME, "")
            self.fill(self.TASK_NAME, name)
        if description is not None:
            self.page.fill(self.TASK_DESCRIPTION, "")
            self.fill(self.TASK_DESCRIPTION, description)
        if status is not None:
            self.select_option(self.TASK_STATUS, status)
        if priority is not None:
            self.select_option(self.TASK_PRIORITY, priority)
        if due_date is not None:
            self.fill(self.TASK_DUE_DATE, due_date)
        self.click(self.BTN_SUBMIT)

    def get_current_name(self):
        return self.page.input_value(self.TASK_NAME)

    def get_current_description(self):
        return self.page.input_value(self.TASK_DESCRIPTION)

    def get_current_status(self):
        return self.page.input_value(self.TASK_STATUS)

    def get_current_priority(self):
        return self.page.input_value(self.TASK_PRIORITY)

    def get_name_error(self):
        if self.is_visible(self.NAME_ERROR):
            return self.get_text(self.NAME_ERROR)
        return None

    @allure.step("Click cancel button")
    def click_cancel(self):
        self.click(self.BTN_CANCEL)

    def get_page_title(self):
        return self.get_text(self.PAGE_TITLE)
