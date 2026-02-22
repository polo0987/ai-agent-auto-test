import allure
from tests.pages.base_page import BasePage


class TaskDetailPage(BasePage):
    """Page object for the task detail page."""

    # Selectors
    PAGE_TITLE = "#page-title"
    BTN_EDIT = "#btn-edit"
    BTN_DELETE = "#btn-delete"
    DETAIL_ID = "#detail-id"
    DETAIL_NAME = "#detail-name"
    DETAIL_DESCRIPTION = "#detail-description"
    DETAIL_STATUS = "#detail-status"
    DETAIL_PRIORITY = "#detail-priority"
    DETAIL_DUE_DATE = "#detail-due-date"
    DETAIL_CREATED_AT = "#detail-created-at"
    DETAIL_UPDATED_AT = "#detail-updated-at"
    BREADCRUMB_TASK_NAME = "#breadcrumb-task-name"

    # Delete modal selectors
    DELETE_MODAL_TITLE = "#delete-modal-title"
    CONFIRM_NAME_INPUT = "#confirm-name"
    BTN_DELETE_CANCEL = "#btn-delete-cancel"
    BTN_DELETE_CONFIRM = "#btn-delete-confirm"
    DELETE_ERROR = "#delete-error"

    def navigate_to_task(self, task_id):
        super().navigate(f"/tasks/{task_id}")

    def get_task_name(self):
        return self.get_text(self.DETAIL_NAME)

    def get_task_description(self):
        return self.get_text(self.DETAIL_DESCRIPTION)

    def get_task_status(self):
        return self.get_text(self.DETAIL_STATUS).strip()

    def get_task_priority(self):
        return self.get_text(self.DETAIL_PRIORITY).strip()

    def get_task_due_date(self):
        return self.get_text(self.DETAIL_DUE_DATE)

    @allure.step("Click edit button")
    def click_edit(self):
        self.click(self.BTN_EDIT)

    @allure.step("Click delete button to open confirmation modal")
    def click_delete(self):
        self.click(self.BTN_DELETE)
        self.page.wait_for_selector(self.CONFIRM_NAME_INPUT, state="visible")

    @allure.step("Confirm deletion with name={name}")
    def confirm_delete(self, name):
        self.fill(self.CONFIRM_NAME_INPUT, name)
        self.click(self.BTN_DELETE_CONFIRM)

    @allure.step("Cancel deletion")
    def cancel_delete(self):
        self.click(self.BTN_DELETE_CANCEL)

    def get_delete_error(self):
        if self.is_visible(self.DELETE_ERROR):
            return self.get_text(self.DELETE_ERROR)
        return None
