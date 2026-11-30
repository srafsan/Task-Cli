from enum import StrEnum


class CommandType(StrEnum):
    ADD = "add"
    UPDATE = "update"
    DELETE = "delete"
    MARK_IN_PROGRESS = "mark-in-progress"
    MARK_DONE = "mark-done"
    LIST = "list"


class StatusType(StrEnum):
    TODO = "todo"
    DONE = "done"
    IN_PROGRESS = "in-progress"
