import sys

from task_cli.storage import (
    add_task,
    delete_task,
    get_tasks,
    get_tasks_by_status,
    update_task,
    update_task_progress,
)
from task_cli.utils import choices

USAGE_TEXT = """Usage:
  task-cli add "<description>"
  task-cli update <id> "<description>"
  task-cli delete <id>
  task-cli mark-in-progress <id>
  task-cli mark-done <id>
  task-cli list [todo|in-progress|done]"""


def parse_task_id(raw_id: str) -> int | None:
    try:
        task_id = int(raw_id)
        if task_id <= 0:
            print("Error: Task ID must be a positive integer.")
            return None
        return task_id
    except ValueError:
        print(f"Error: Invalid task ID '{raw_id}'. Task ID must be an integer.")
        return None


def main() -> None:
    args = sys.argv[1:]

    if not args or args[0] in ("-h", "--help", "help"):
        print(USAGE_TEXT)
        return

    command = args[0]

    if command == choices.CommandType.ADD:
        if len(args) < 2:
            print(
                'Error: Missing task description. Usage: task-cli add "<description>"'
            )
            return
        if len(args) > 2:
            print(
                "Error: Too many arguments for 'add'. Wrap the description in quotes."
            )
            return
        add_task(args[1])

    elif command == choices.CommandType.UPDATE:
        if len(args) < 3:
            print(
                "Error: Missing arguments for 'update'. Usage: task-cli update <id> \"<description>\""
            )
            return
        if len(args) > 3:
            print(
                "Error: Too many arguments for 'update'. Wrap the description in quotes."
            )
            return
        task_id = parse_task_id(args[1])
        if task_id is not None:
            update_task(task_id, args[2])

    elif command == choices.CommandType.DELETE:
        if len(args) != 2:
            print("Error: Invalid arguments for 'delete'. Usage: task-cli delete <id>")
            return
        task_id = parse_task_id(args[1])
        if task_id is not None:
            delete_task(task_id)

    elif command in (
        choices.CommandType.MARK_IN_PROGRESS,
        choices.CommandType.MARK_DONE,
    ):
        if len(args) != 2:
            print(
                f"Error: Invalid arguments for '{command}'. Usage: task-cli {command} <id>"
            )
            return
        task_id = parse_task_id(args[1])
        if task_id is not None:
            update_task_progress(task_id, command)

    elif command == choices.CommandType.LIST:
        if len(args) == 1:
            get_tasks()
        elif len(args) == 2:
            get_tasks_by_status(args[1])
        else:
            print(
                "Error: Too many arguments for 'list'. Usage: task-cli list [todo|in-progress|done]"
            )

    else:
        print(f"Error: Unknown command '{command}'.\n\n{USAGE_TEXT}")


if __name__ == "__main__":
    main()
