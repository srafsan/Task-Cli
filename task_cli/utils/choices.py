from enum import StrEnum


class CommandType(StrEnum):
    ADD = "add"
    UPDATE = "update"
    DELETE = "delete"
    MARK_IN_PROGRESS = "mark-in-progress"
    MARK_DONE = "mark-done"
    LIST = "list"


class StatusType(StrEnum):
    TODO = "mark-todo"
    DONE = "mark-done"
    IN_PROGRESS = "mark-in-progress"

status_type_map ={
    StatusType.TODO: "todo",
    StatusType.DONE: "done",
    StatusType.IN_PROGRESS: "in-progress"
}
