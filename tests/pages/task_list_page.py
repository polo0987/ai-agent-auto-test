import allure
from tests.pages.base_page import BasePage


class TaskListPage(BasePage):
    """Page object for the task list page."""

    PATH = "/tasks"

    # Selectors
    PAGE_TITLE = "#page-title"
    BTN_REFRESH = "#btn-refresh"
    BTN_CREATE_TASK = "#btn-create-task"
    SEARCH_INPUT = "#search-input"
    STATUS_FILTER = "#status-filter"
    BTN_SEARCH = "#btn-search"
    TASK_COUNT = "#task-count"
    TASK_TABLE = "#task-table"
    TASK_TABLE_BODY = "#task-table-body"
    NO_TASKS_MESSAGE = "#no-tasks-message"
    NAV_USERNAME = "#nav-username"
    BTN_LOGOUT = "#btn-logout"

    def navigate(self, path=None):
        super().navigate(self.PATH)

    def get_page_title(self):
        return self.get_text(self.PAGE_TITLE)

    @allure.step("Click create task button")
    def click_create_task(self):
        self.click(self.BTN_CREATE_TASK)

    @allure.step("Search tasks with keyword={keyword}")
    def search_tasks(self, keyword):
        self.fill(self.SEARCH_INPUT, keyword)
        self.click(self.BTN_SEARCH)

    @allure.step("Filter tasks by status={status}")
    def filter_by_status(self, status):
        self.select_option(self.STATUS_FILTER, status)
        self.click(self.BTN_SEARCH)

    @allure.step("Search and filter: keyword={keyword}, status={status}")
    def search_and_filter(self, keyword="", status=""):
        self.fill(self.SEARCH_INPUT, keyword)
        self.select_option(self.STATUS_FILTER, status)
        self.click(self.BTN_SEARCH)

    def get_task_count_text(self):
        return self.get_text(self.TASK_COUNT)

    def get_task_rows(self):
        return self.page.query_selector_all(".task-row")

    def click_task_link(self, task_id):
        self.click(f"#task-link-{task_id}")

    def get_task_status(self, task_id):
        return self.get_text(f"#task-status-{task_id}").strip()

    def get_task_priority(self, task_id):
        return self.get_text(f"#task-priority-{task_id}").strip()

    @allure.step("Click refresh button")
    def click_refresh(self):
        self.click(self.BTN_REFRESH)

    def is_no_tasks_visible(self):
        return self.is_visible(self.NO_TASKS_MESSAGE)

    def get_username_display(self):
        return self.get_text(self.NAV_USERNAME)

    @allure.step("Click logout button")
    def click_logout(self):
        self.click(self.BTN_LOGOUT)
