import json
from datetime import datetime
from pathlib import Path

from task_cli.utils import choices

FILE_PATH = Path("tasks.json")


def load_tasks() -> list[dict]:
    if not FILE_PATH.exists():
        return []

    with open(FILE_PATH, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []


def save_tasks(tasks: list[dict]) -> bool:
    try:
        with open(FILE_PATH, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4)
        return True
    except OSError as e:
        print(f"Error: Failed to save tasks ({e}).")
        return False


def add_task(description: str) -> None:
    tasks = load_tasks()

    task_id = max((task["id"] for task in tasks), default=0) + 1
    now = datetime.now().isoformat()

    new_task = {
        "id": task_id,
        "description": description,
        "status": choices.StatusType.TODO.value,
        "createdAt": now,
        "updatedAt": now,
    }

    tasks.append(new_task)
    if save_tasks(tasks=tasks):
        print(f"Task added successfully. (ID: {task_id})")


def update_task(task_id: int, task_description: str) -> None:
    tasks = load_tasks()
    now = datetime.now().isoformat()

    for task in tasks:
        if task["id"] == task_id:
            task.update(description=task_description, updatedAt=now)
            if save_tasks(tasks=tasks):
                print(f"Task updated successfully. (ID: {task_id})")
            return

    print(f"Task not found. (ID: {task_id})")


def delete_task(task_id: int) -> None:
    tasks = load_tasks()
    updated_tasks = [task for task in tasks if task["id"] != task_id]

    if len(updated_tasks) == len(tasks):
        print(f"Task not found. (ID: {task_id})")
        return

    if save_tasks(updated_tasks):
        print(f"Task deleted successfully. (ID: {task_id})")


def update_task_progress(task_id: int, task_status: str) -> None:
    tasks = load_tasks()
    now = datetime.now().isoformat()
    status = choices.status_type_map[choices.StatusType(task_status)]

    for task in tasks:
        if task["id"] == task_id:
            if task.get("status") == status:
                print(f"Task (ID: {task_id}) is already marked as '{status}'.")
                return
            task.update(status=status, updatedAt=now)
            if save_tasks(tasks=tasks):
                print(f"Task status updated successfully. (ID: {task_id})")
            return

    print(f"Task not found. (ID: {task_id})")

def get_tasks() -> None:
    tasks = load_tasks()
    print(tasks)

def get_tasks_by_status(task_status: str) -> None:
    tasks = load_tasks()

    tasks_by_status = [task for task in tasks if task["status"] == task_status]
    print(tasks_by_status)
