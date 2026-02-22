import allure
import pytest
from tests.pages.task_detail_page import TaskDetailPage
from tests.pages.task_edit_page import TaskEditPage
from tests.utils.data_cleanup import (
    create_task_via_api, cleanup_tasks_by_prefix
)
from tests.utils.screenshot_helper import take_screenshot

PREFIX = "S2Edit_"


@allure.epic("Task Manager")
@allure.feature("Edit Task")
class TestTaskEdit:

    def setup_method(self):
        cleanup_tasks_by_prefix(PREFIX)

    def teardown_method(self):
        cleanup_tasks_by_prefix(PREFIX)

    @allure.story("Edit Task")
    @allure.title("TC017 - Edit task name successfully")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    @pytest.mark.scenario2
    def test_edit_name(self, logged_in_page):
        task_id = create_task_via_api(f"{PREFIX}EditName")

        detail_page = TaskDetailPage(logged_in_page)
        detail_page.navigate_to_task(task_id)
        detail_page.click_edit()

        edit_page = TaskEditPage(logged_in_page)
        assert edit_page.get_current_name() == f"{PREFIX}EditName"
        edit_page.update_task(name=f"{PREFIX}EditNameUpdated")

        logged_in_page.wait_for_url(f"**/tasks/{task_id}")
        detail_page = TaskDetailPage(logged_in_page)
        assert f"{PREFIX}EditNameUpdated" == detail_page.get_task_name()
        take_screenshot(logged_in_page, "TC017_edit_name")

    @allure.story("Edit Task")
    @allure.title("TC018 - Change task status to done")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.scenario2
    def test_edit_status_done(self, logged_in_page):
        task_id = create_task_via_api(f"{PREFIX}StatusDone")

        detail_page = TaskDetailPage(logged_in_page)
        detail_page.navigate_to_task(task_id)
        detail_page.click_edit()

        edit_page = TaskEditPage(logged_in_page)
        edit_page.update_task(status="done")

        logged_in_page.wait_for_url(f"**/tasks/{task_id}")
        detail_page = TaskDetailPage(logged_in_page)
        assert "done" == detail_page.get_task_status()
        take_screenshot(logged_in_page, "TC018_status_done")

    @allure.story("Edit Task")
    @allure.title("TC019 - Edit all fields successfully")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.scenario2
    def test_edit_all_fields(self, logged_in_page):
        task_id = create_task_via_api(f"{PREFIX}EditAll")

        detail_page = TaskDetailPage(logged_in_page)
        detail_page.navigate_to_task(task_id)
        detail_page.click_edit()

        edit_page = TaskEditPage(logged_in_page)
        edit_page.update_task(
            name=f"{PREFIX}EditAllUpdated",
            description="Updated description",
            status="in_progress",
            priority="high",
            due_date="2026-12-25",
        )

        logged_in_page.wait_for_url(f"**/tasks/{task_id}")
        detail_page = TaskDetailPage(logged_in_page)
        assert f"{PREFIX}EditAllUpdated" == detail_page.get_task_name()
        assert "Updated description" == detail_page.get_task_description()
        assert "in_progress" == detail_page.get_task_status()
        assert "high" == detail_page.get_task_priority()
        assert "2026-12-25" == detail_page.get_task_due_date()
        take_screenshot(logged_in_page, "TC019_edit_all_fields")

    @allure.story("Edit Task")
    @allure.title("TC020 - Empty name shows validation error")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.scenario2
    def test_edit_empty_name(self, logged_in_page):
        task_id = create_task_via_api(f"{PREFIX}EmptyNameTest")

        edit_page = TaskEditPage(logged_in_page)
        edit_page.navigate_to_edit(task_id)
        edit_page.update_task(name="")

        error = edit_page.get_name_error()
        assert error is not None
        assert "required" in error.lower()
        take_screenshot(logged_in_page, "TC020_edit_empty_name")

    @allure.story("Edit Task")
    @allure.title("TC021 - Cancel returns to detail page")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.scenario2
    def test_cancel_edit(self, logged_in_page):
        task_id = create_task_via_api(f"{PREFIX}CancelEdit")

        edit_page = TaskEditPage(logged_in_page)
        edit_page.navigate_to_edit(task_id)
        # Modify the name but click cancel instead of submit
        edit_page.page.fill(edit_page.TASK_NAME, "")
        edit_page.fill(edit_page.TASK_NAME, f"{PREFIX}Modified")
        edit_page.click_cancel()

        logged_in_page.wait_for_url(f"**/tasks/{task_id}")
        detail_page = TaskDetailPage(logged_in_page)
        # Name should still be original
        assert f"{PREFIX}CancelEdit" == detail_page.get_task_name()
        take_screenshot(logged_in_page, "TC021_cancel_edit")
