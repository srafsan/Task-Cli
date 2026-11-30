import sys

from task_cli.storage import add_task, update_task
from task_cli.utils import choices


def main():
    command = sys.argv[1]

    if command == choices.CommandType.ADD:
        comment = sys.argv[2]
        add_task(comment)

    elif command == choices.CommandType.UPDATE:
        task_id, task_description = int(sys.argv[2]), sys.argv[3]
        update_task(task_id, task_description)


if __name__ == "__main__":
    main()
