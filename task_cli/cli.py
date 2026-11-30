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


def main() -> None:
    command = sys.argv[1]

    if command == choices.CommandType.ADD:
        task_description = sys.argv[2]
        add_task(task_description)

    elif command == choices.CommandType.UPDATE:
        task_id, task_description = int(sys.argv[2]), sys.argv[3]
        update_task(task_id, task_description)

    elif command == choices.CommandType.DELETE:
        task_id = int(sys.argv[2])
        delete_task(task_id)

    elif command in [
        choices.CommandType.MARK_IN_PROGRESS,
        choices.CommandType.MARK_DONE,
    ]:
        task_id = int(sys.argv[2])
        update_task_progress(task_id, command)

    elif command == choices.CommandType.LIST:
        if len(sys.argv) == 3:
            status = sys.argv[2]
            get_tasks_by_status(status)
        else:
            get_tasks()

    else:
        print("Command not available.")


if __name__ == "__main__":
    main()
