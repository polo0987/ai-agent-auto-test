import allure
import pytest
from tests.pages.task_detail_page import TaskDetailPage
from tests.pages.task_list_page import TaskListPage
from tests.utils.data_cleanup import (
    create_task_via_api, cleanup_tasks_by_prefix
)
from tests.utils.screenshot_helper import take_screenshot

PREFIX = "S2Del_"


@allure.epic("Task Manager")
@allure.feature("Delete Task")
class TestTaskDelete:

    def setup_method(self):
        cleanup_tasks_by_prefix(PREFIX)

    def teardown_method(self):
        cleanup_tasks_by_prefix(PREFIX)

    @allure.story("Delete Task")
    @allure.title("TC022 - Delete task with correct name confirmation")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    @pytest.mark.scenario2
    def test_delete_success(self, logged_in_page):
        task_name = f"{PREFIX}DeleteSuccess"
        task_id = create_task_via_api(task_name)

        detail_page = TaskDetailPage(logged_in_page)
        detail_page.navigate_to_task(task_id)
        detail_page.click_delete()
        detail_page.confirm_delete(task_name)

        logged_in_page.wait_for_url("**/tasks")
        task_list = TaskListPage(logged_in_page)
        task_list.search_tasks(task_name)
        assert task_list.is_no_tasks_visible()
        take_screenshot(logged_in_page, "TC022_delete_success")

    @allure.story("Delete Task")
    @allure.title("TC023 - Delete fails with wrong name")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.scenario2
    def test_delete_wrong_name(self, logged_in_page):
        task_name = f"{PREFIX}DeleteFail"
        task_id = create_task_via_api(task_name)

        detail_page = TaskDetailPage(logged_in_page)
        detail_page.navigate_to_task(task_id)
        detail_page.click_delete()
        detail_page.confirm_delete("WrongName")

        # Should show error message after form submission
        logged_in_page.wait_for_selector("#delete-error", timeout=5000)
        error = detail_page.get_delete_error()
        assert error is not None
        assert "does not match" in error
        take_screenshot(logged_in_page, "TC023_delete_wrong_name")

    @allure.story("Delete Task")
    @allure.title("TC024 - Cancel delete closes modal")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.scenario2
    def test_cancel_delete(self, logged_in_page):
        task_name = f"{PREFIX}CancelDel"
        task_id = create_task_via_api(task_name)

        detail_page = TaskDetailPage(logged_in_page)
        detail_page.navigate_to_task(task_id)
        detail_page.click_delete()
        detail_page.cancel_delete()

        # Should stay on detail page
        logged_in_page.wait_for_timeout(500)
        assert f"/tasks/{task_id}" in logged_in_page.url
        assert task_name == detail_page.get_task_name()
        take_screenshot(logged_in_page, "TC024_cancel_delete")
