import allure
import pytest
from tests.pages.task_list_page import TaskListPage
from tests.pages.task_create_page import TaskCreatePage
from tests.utils.data_cleanup import cleanup_tasks_by_prefix
from tests.utils.screenshot_helper import take_screenshot

PREFIX = "S2Create_"


@allure.epic("Task Manager")
@allure.feature("Create Task")
class TestTaskCreate:

    def setup_method(self):
        cleanup_tasks_by_prefix(PREFIX)

    def teardown_method(self):
        cleanup_tasks_by_prefix(PREFIX)

    @allure.story("Create Task")
    @allure.title("TC011 - Create task with all fields")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    @pytest.mark.scenario2
    def test_create_full_task(self, logged_in_page):
        task_list = TaskListPage(logged_in_page)
        task_list.click_create_task()

        create_page = TaskCreatePage(logged_in_page)
        assert "Create New Task" in create_page.get_page_title()
        create_page.create_task(
            name=f"{PREFIX}FullTask",
            description="Full task description",
            priority="high",
            due_date="2026-12-31",
        )

        logged_in_page.wait_for_url("**/tasks")
        task_list = TaskListPage(logged_in_page)
        task_list.search_tasks(f"{PREFIX}FullTask")
        rows = task_list.get_task_rows()
        assert len(rows) >= 1
        take_screenshot(logged_in_page, "TC011_create_full_task")

    @allure.story("Create Task")
    @allure.title("TC012 - Create task with only required fields")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.scenario2
    def test_create_minimal_task(self, logged_in_page):
        task_list = TaskListPage(logged_in_page)
        task_list.click_create_task()

        create_page = TaskCreatePage(logged_in_page)
        create_page.create_task(name=f"{PREFIX}MinTask")

        logged_in_page.wait_for_url("**/tasks")
        task_list = TaskListPage(logged_in_page)
        task_list.search_tasks(f"{PREFIX}MinTask")
        rows = task_list.get_task_rows()
        assert len(rows) >= 1
        take_screenshot(logged_in_page, "TC012_create_minimal_task")

    @allure.story("Create Task")
    @allure.title("TC013 - Empty name shows validation error")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.scenario2
    def test_create_empty_name(self, logged_in_page):
        task_list = TaskListPage(logged_in_page)
        task_list.click_create_task()

        create_page = TaskCreatePage(logged_in_page)
        create_page.create_task(name="")

        # Should stay on create page with error
        error = create_page.get_name_error()
        assert error is not None
        assert "required" in error.lower()
        take_screenshot(logged_in_page, "TC013_empty_name_error")

    @allure.story("Create Task")
    @allure.title("TC014 - Cancel returns to task list")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.scenario2
    def test_cancel_create(self, logged_in_page):
        task_list = TaskListPage(logged_in_page)
        task_list.click_create_task()

        create_page = TaskCreatePage(logged_in_page)
        create_page.fill(create_page.TASK_NAME, f"{PREFIX}CancelTask")
        create_page.click_cancel()

        logged_in_page.wait_for_url("**/tasks")
        assert "/tasks" in logged_in_page.url
        take_screenshot(logged_in_page, "TC014_cancel_create")
