import allure
import pytest
from tests.pages.task_list_page import TaskListPage
from tests.utils.data_cleanup import (
    create_task_via_api, cleanup_tasks_by_prefix
)
from tests.utils.screenshot_helper import take_screenshot

PREFIX = "S2List_"


@allure.epic("Task Manager")
@allure.feature("Task List")
class TestTaskList:

    def setup_method(self):
        cleanup_tasks_by_prefix(PREFIX)

    def teardown_method(self):
        cleanup_tasks_by_prefix(PREFIX)

    @allure.story("Page Elements")
    @allure.title("TC006 - Task list page has all required elements")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.scenario2
    def test_page_elements(self, logged_in_page):
        task_list = TaskListPage(logged_in_page)
        assert "Task List" in task_list.get_page_title()
        assert task_list.is_visible(task_list.BTN_CREATE_TASK)
        assert task_list.is_visible(task_list.SEARCH_INPUT)
        assert task_list.is_visible(task_list.STATUS_FILTER)
        assert task_list.is_visible(task_list.BTN_SEARCH)
        assert task_list.is_visible(task_list.BTN_REFRESH)
        assert task_list.is_visible(task_list.TASK_COUNT)
        take_screenshot(logged_in_page, "TC006_page_elements")

    @allure.story("Empty State")
    @allure.title("TC007 - Show empty state when no tasks")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.scenario2
    def test_empty_state(self, logged_in_page):
        # Search for non-existent prefix to get empty results
        task_list = TaskListPage(logged_in_page)
        task_list.search_tasks("XXXXXXNOTEXIST_EMPTY")

        assert task_list.is_no_tasks_visible()
        count_text = task_list.get_task_count_text()
        assert "0" in count_text
        take_screenshot(logged_in_page, "TC007_empty_state")

    @allure.story("Search")
    @allure.title("TC008 - Search tasks by name")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    @pytest.mark.scenario2
    def test_search_by_name(self, logged_in_page):
        create_task_via_api(f"{PREFIX}SearchTarget")
        create_task_via_api(f"{PREFIX}OtherTask")

        task_list = TaskListPage(logged_in_page)
        task_list.navigate()
        task_list.search_tasks(f"{PREFIX}SearchTarget")

        rows = task_list.get_task_rows()
        assert len(rows) >= 1
        count_text = task_list.get_task_count_text()
        assert "1" in count_text
        take_screenshot(logged_in_page, "TC008_search_by_name")

    @allure.story("Filter")
    @allure.title("TC009 - Filter tasks by status")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.scenario2
    def test_filter_by_status(self, logged_in_page):
        create_task_via_api(f"{PREFIX}TodoTask")

        task_list = TaskListPage(logged_in_page)
        task_list.navigate()
        task_list.filter_by_status("todo")

        rows = task_list.get_task_rows()
        assert len(rows) >= 1
        take_screenshot(logged_in_page, "TC009_filter_by_status")

    @allure.story("Search")
    @allure.title("TC010 - Search non-existent task shows empty")
    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.scenario2
    def test_search_no_results(self, logged_in_page):
        task_list = TaskListPage(logged_in_page)
        task_list.search_tasks("XXXXXXNOTEXIST")

        assert task_list.is_no_tasks_visible()
        count_text = task_list.get_task_count_text()
        assert "0" in count_text
        take_screenshot(logged_in_page, "TC010_search_no_results")
