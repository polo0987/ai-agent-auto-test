"""
Scenario 1: API tests for batch delete functionality.
Auto-generated based on code diff: feature/batch-delete

The diff shows:
- New API endpoint: POST /api/tasks/batch-delete
- Accepts JSON body with task_ids list
- Returns deleted_count and not_found_ids
- Returns 400 if task_ids is empty
"""
import allure
import pytest
import requests
from tests.config import Config

PREFIX = "S1API_"
API_URL = f"{Config.API_BASE_URL}/tasks"
BATCH_DELETE_URL = f"{Config.API_BASE_URL}/tasks/batch-delete"


def create_task(name, **kwargs):
    resp = requests.post(API_URL, data={"name": name, **kwargs})
    resp.raise_for_status()
    return resp.json()["id"]


def cleanup_by_prefix(prefix):
    resp = requests.get(API_URL, params={"search": prefix})
    if resp.status_code == 200:
        for t in resp.json().get("tasks", []):
            if t["name"].startswith(prefix):
                requests.delete(f"{API_URL}/{t['id']}")


@allure.epic("Task Manager")
@allure.feature("Batch Delete API")
@pytest.mark.scenario1
class TestBatchDeleteAPI:

    def setup_method(self):
        cleanup_by_prefix(PREFIX)

    def teardown_method(self):
        cleanup_by_prefix(PREFIX)

    @allure.story("Normal Batch Delete")
    @allure.title("Batch delete multiple existing tasks")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_batch_delete_multiple(self):
        id1 = create_task(f"{PREFIX}Task1")
        id2 = create_task(f"{PREFIX}Task2")
        id3 = create_task(f"{PREFIX}Task3")

        resp = requests.post(
            BATCH_DELETE_URL,
            json={"task_ids": [id1, id2, id3]},
        )
        assert resp.status_code == 200
        data = resp.json()
        assert data["deleted_count"] == 3
        assert "not_found_ids" not in data

        # Verify tasks no longer exist
        for tid in [id1, id2, id3]:
            r = requests.get(f"{API_URL}/{tid}")
            assert r.status_code == 404

    @allure.story("Normal Batch Delete")
    @allure.title("Batch delete single task")
    @allure.severity(allure.severity_level.NORMAL)
    def test_batch_delete_single(self):
        tid = create_task(f"{PREFIX}Single")

        resp = requests.post(
            BATCH_DELETE_URL,
            json={"task_ids": [tid]},
        )
        assert resp.status_code == 200
        data = resp.json()
        assert data["deleted_count"] == 1

        r = requests.get(f"{API_URL}/{tid}")
        assert r.status_code == 404

    @allure.story("Edge Cases")
    @allure.title("Batch delete with empty list returns 400")
    @allure.severity(allure.severity_level.NORMAL)
    def test_batch_delete_empty_list(self):
        resp = requests.post(
            BATCH_DELETE_URL,
            json={"task_ids": []},
        )
        assert resp.status_code == 400
        assert "empty" in resp.json()["detail"].lower()

    @allure.story("Edge Cases")
    @allure.title("Batch delete with non-existent IDs")
    @allure.severity(allure.severity_level.NORMAL)
    def test_batch_delete_nonexistent_ids(self):
        resp = requests.post(
            BATCH_DELETE_URL,
            json={"task_ids": [99991, 99992, 99993]},
        )
        assert resp.status_code == 200
        data = resp.json()
        assert data["deleted_count"] == 0
        assert set(data["not_found_ids"]) == {99991, 99992, 99993}

    @allure.story("Edge Cases")
    @allure.title("Batch delete with mix of existing and non-existent IDs")
    @allure.severity(allure.severity_level.NORMAL)
    def test_batch_delete_mixed_ids(self):
        tid = create_task(f"{PREFIX}Mixed")

        resp = requests.post(
            BATCH_DELETE_URL,
            json={"task_ids": [tid, 99999]},
        )
        assert resp.status_code == 200
        data = resp.json()
        assert data["deleted_count"] == 1
        assert data["not_found_ids"] == [99999]

    @allure.story("Normal Batch Delete")
    @allure.title("Batch delete response message format")
    @allure.severity(allure.severity_level.MINOR)
    def test_batch_delete_response_format(self):
        id1 = create_task(f"{PREFIX}Format1")
        id2 = create_task(f"{PREFIX}Format2")

        resp = requests.post(
            BATCH_DELETE_URL,
            json={"task_ids": [id1, id2]},
        )
        data = resp.json()
        assert "message" in data
        assert "deleted_count" in data
        assert "2" in data["message"]

    @allure.story("Edge Cases")
    @allure.title("Batch delete same ID twice processes both")
    @allure.severity(allure.severity_level.MINOR)
    def test_batch_delete_duplicate_ids(self):
        tid = create_task(f"{PREFIX}Dup")

        resp = requests.post(
            BATCH_DELETE_URL,
            json={"task_ids": [tid, tid]},
        )
        assert resp.status_code == 200
        data = resp.json()
        assert data["deleted_count"] >= 1
        # Verify the task is actually deleted
        r = requests.get(f"{API_URL}/{tid}")
        assert r.status_code == 404
