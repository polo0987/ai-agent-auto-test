"""
Scenario 1: E2E/UI tests for batch delete functionality.
Auto-generated based on code diff: feature/batch-delete

The diff shows UI changes:
- Checkbox column added to task table (#select-all, .task-checkbox)
- "Batch Delete" button (#btn-batch-delete) appears when tasks are selected
- Batch delete confirmation modal (#batchDeleteModal)
- JavaScript functions: toggleSelectAll, updateBatchCount, batchDelete, confirmBatchDelete
"""
import allure
import pytest
from tests.pages.task_list_page import TaskListPage
from tests.utils.data_cleanup import (
    create_task_via_api, cleanup_tasks_by_prefix
)
from tests.utils.screenshot_helper import take_screenshot

PREFIX = "S1UI_"


@allure.epic("Task Manager")
@allure.feature("Batch Delete UI")
@pytest.mark.scenario1
class TestBatchDeleteUI:

    def setup_method(self):
        cleanup_tasks_by_prefix(PREFIX)

    def teardown_method(self):
        cleanup_tasks_by_prefix(PREFIX)

    @allure.story("Checkbox Selection")
    @allure.title("Select individual task checkbox shows batch delete button")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_select_checkbox_shows_button(self, logged_in_page):
        tid = create_task_via_api(f"{PREFIX}Check1")

        task_list = TaskListPage(logged_in_page)
        task_list.navigate()

        # Initially batch delete button should be hidden
        assert not logged_in_page.is_visible("#btn-batch-delete")

        # Check the task checkbox
        logged_in_page.click(f"#checkbox-{tid}")

        # Batch delete button should appear
        assert logged_in_page.is_visible("#btn-batch-delete")
        count_text = logged_in_page.text_content("#batch-count")
        assert count_text == "1"
        take_screenshot(logged_in_page, "S1_checkbox_shows_button")

    @allure.story("Checkbox Selection")
    @allure.title("Select all checkbox selects all tasks")
    @allure.severity(allure.severity_level.NORMAL)
    def test_select_all_checkbox(self, logged_in_page):
        create_task_via_api(f"{PREFIX}All1")
        create_task_via_api(f"{PREFIX}All2")
        create_task_via_api(f"{PREFIX}All3")

        task_list = TaskListPage(logged_in_page)
        task_list.navigate()

        # Click select all checkbox
        logged_in_page.click("#select-all")

        # All individual checkboxes should be checked
        checkboxes = logged_in_page.query_selector_all(".task-checkbox")
        for cb in checkboxes:
            assert cb.is_checked()

        count_text = logged_in_page.text_content("#batch-count")
        assert int(count_text) >= 3
        take_screenshot(logged_in_page, "S1_select_all")

    @allure.story("Checkbox Selection")
    @allure.title("Deselect all unchecks all tasks")
    @allure.severity(allure.severity_level.NORMAL)
    def test_deselect_all(self, logged_in_page):
        create_task_via_api(f"{PREFIX}Desel1")
        create_task_via_api(f"{PREFIX}Desel2")

        task_list = TaskListPage(logged_in_page)
        task_list.navigate()

        # Select all then deselect all
        logged_in_page.click("#select-all")
        logged_in_page.click("#select-all")

        # Batch delete button should be hidden
        assert not logged_in_page.is_visible("#btn-batch-delete")
        take_screenshot(logged_in_page, "S1_deselect_all")

    @allure.story("Batch Delete")
    @allure.title("Batch delete selected tasks via UI")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_batch_delete_via_ui(self, logged_in_page):
        tid1 = create_task_via_api(f"{PREFIX}Del1")
        tid2 = create_task_via_api(f"{PREFIX}Del2")
        create_task_via_api(f"{PREFIX}Keep1")

        task_list = TaskListPage(logged_in_page)
        task_list.navigate()

        # Select tasks to delete
        logged_in_page.click(f"#checkbox-{tid1}")
        logged_in_page.click(f"#checkbox-{tid2}")

        # Click batch delete button
        logged_in_page.click("#btn-batch-delete")

        # Confirm in modal
        logged_in_page.wait_for_selector("#batchDeleteModal.show", timeout=3000)
        modal_count = logged_in_page.text_content("#batch-delete-count")
        assert modal_count == "2"

        logged_in_page.click("#btn-batch-confirm")

        # Wait for page reload
        logged_in_page.wait_for_load_state("networkidle")

        # Verify deleted tasks are gone but kept task remains
        task_list.search_tasks(PREFIX)
        page_content = logged_in_page.content()
        assert f"{PREFIX}Del1" not in page_content
        assert f"{PREFIX}Del2" not in page_content
        assert f"{PREFIX}Keep1" in page_content
        take_screenshot(logged_in_page, "S1_batch_delete_success")

    @allure.story("Batch Delete")
    @allure.title("Cancel batch delete modal does not delete")
    @allure.severity(allure.severity_level.NORMAL)
    def test_cancel_batch_delete(self, logged_in_page):
        tid = create_task_via_api(f"{PREFIX}Cancel1")

        task_list = TaskListPage(logged_in_page)
        task_list.navigate()

        # Select and open modal
        logged_in_page.click(f"#checkbox-{tid}")
        logged_in_page.click("#btn-batch-delete")

        logged_in_page.wait_for_selector("#batchDeleteModal.show", timeout=3000)

        # Cancel
        logged_in_page.click("#btn-batch-cancel")
        logged_in_page.wait_for_timeout(500)

        # Task should still exist
        task_list.search_tasks(f"{PREFIX}Cancel1")
        rows = task_list.get_task_rows()
        assert len(rows) >= 1
        take_screenshot(logged_in_page, "S1_cancel_batch_delete")

    @allure.story("Batch Delete")
    @allure.title("Select all and batch delete all tasks")
    @allure.severity(allure.severity_level.NORMAL)
    def test_select_all_and_delete(self, logged_in_page):
        create_task_via_api(f"{PREFIX}BAll1")
        create_task_via_api(f"{PREFIX}BAll2")

        task_list = TaskListPage(logged_in_page)
        task_list.navigate()
        task_list.search_tasks(PREFIX)

        # Select all
        logged_in_page.click("#select-all")

        # Batch delete
        logged_in_page.click("#btn-batch-delete")
        logged_in_page.wait_for_selector("#batchDeleteModal.show", timeout=3000)
        logged_in_page.click("#btn-batch-confirm")

        logged_in_page.wait_for_load_state("networkidle")

        # Search for prefix should return no results
        task_list.search_tasks(PREFIX)
        count_text = task_list.get_task_count_text()
        assert "0" in count_text
        take_screenshot(logged_in_page, "S1_select_all_delete")
