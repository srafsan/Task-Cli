import sys

from task_cli.storage import add_task
from task_cli.utils import choices


def main():
    command = sys.argv[1]

    if command == choices.CommandType.ADD:
        comment = sys.argv[2]
        add_task(comment)


if __name__ == "__main__":
    main()
