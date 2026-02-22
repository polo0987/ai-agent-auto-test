import allure
import pytest
from tests.pages.task_detail_page import TaskDetailPage
from tests.utils.data_cleanup import (
    create_task_via_api, cleanup_tasks_by_prefix
)
from tests.utils.screenshot_helper import take_screenshot

PREFIX = "S2Detail_"


@allure.epic("Task Manager")
@allure.feature("Task Detail")
class TestTaskDetail:

    def setup_method(self):
        cleanup_tasks_by_prefix(PREFIX)

    def teardown_method(self):
        cleanup_tasks_by_prefix(PREFIX)

    @allure.story("View Detail")
    @allure.title("TC015 - View task detail page elements")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.scenario2
    def test_detail_page_elements(self, logged_in_page):
        task_id = create_task_via_api(
            f"{PREFIX}DetailView",
            description="Detail test desc",
            priority="high",
        )

        detail_page = TaskDetailPage(logged_in_page)
        detail_page.navigate_to_task(task_id)

        assert "Task Detail" in logged_in_page.text_content("#page-title")
        assert f"{PREFIX}DetailView" == detail_page.get_task_name()
        assert "Detail test desc" == detail_page.get_task_description()
        assert "todo" == detail_page.get_task_status()
        assert "high" == detail_page.get_task_priority()
        assert detail_page.is_visible(detail_page.BTN_EDIT)
        assert detail_page.is_visible(detail_page.BTN_DELETE)
        take_screenshot(logged_in_page, "TC015_detail_elements")

    @allure.story("Breadcrumb")
    @allure.title("TC016 - Breadcrumb navigation works correctly")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.scenario2
    def test_breadcrumb_navigation(self, logged_in_page):
        task_id = create_task_via_api(f"{PREFIX}BreadcrumbTest")

        detail_page = TaskDetailPage(logged_in_page)
        detail_page.navigate_to_task(task_id)

        breadcrumb_text = detail_page.get_text(
            detail_page.BREADCRUMB_TASK_NAME
        )
        assert f"{PREFIX}BreadcrumbTest" in breadcrumb_text

        # Click Task List link in breadcrumb
        logged_in_page.click("ol.breadcrumb a[href='/tasks']")
        logged_in_page.wait_for_url("**/tasks")
        assert "/tasks" in logged_in_page.url
        take_screenshot(logged_in_page, "TC016_breadcrumb")
