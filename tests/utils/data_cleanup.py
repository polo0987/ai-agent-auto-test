import requests
from tests.config import Config


def create_task_via_api(name, description="", priority="medium", due_date=""):
    """Create a task using the API and return the task id."""
    resp = requests.post(
        f"{Config.API_BASE_URL}/tasks",
        data={
            "name": name,
            "description": description,
            "priority": priority,
            "due_date": due_date,
        },
    )
    resp.raise_for_status()
    return resp.json()["id"]


def delete_task_via_api(task_id):
    """Delete a task using the API."""
    resp = requests.delete(f"{Config.API_BASE_URL}/tasks/{task_id}")
    return resp.status_code == 200


def cleanup_tasks_by_prefix(prefix):
    """Delete all tasks whose name starts with the given prefix."""
    resp = requests.get(
        f"{Config.API_BASE_URL}/tasks",
        params={"search": prefix, "page": 1},
    )
    if resp.status_code == 200:
        for task in resp.json().get("tasks", []):
            if task["name"].startswith(prefix):
                delete_task_via_api(task["id"])
