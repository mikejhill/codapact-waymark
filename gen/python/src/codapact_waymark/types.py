"""Types generated from the semantic model. Do not edit."""

# ruff: noqa: E501, UP013
from __future__ import annotations

from os import PathLike
from typing import Literal, NotRequired, TypedDict

__all__ = ['FileContent', 'AddCommentBody', 'AddCommentResponse', 'AddFileBody', 'AddFileResponse', 'AddLabelBody', 'AddLabelResponse', 'AddProjectBody', 'AddProjectResponse', 'AddSectionBody', 'AddSectionResponse', 'AddTaskBody', 'AddTaskBodyPriority', 'AddTaskResponse', 'Attachment', 'Comment', 'CompleteTaskBody', 'CompleteTaskResponse', 'EditCommentBody', 'EditCommentResponse', 'EditProjectBody', 'EditProjectResponse', 'EditSectionBody', 'EditSectionResponse', 'EditTaskBody', 'EditTaskBodyPriority', 'EditTaskResponse', 'Error', 'ErrorError', 'Label', 'ListCommentsResponse', 'ListLabelsResponse', 'ListProjectsResponse', 'ListSectionsResponse', 'ListTasksResponse', 'ListTasksStatus', 'Project', 'ProjectMembersItem', 'RecordCompletionsBody', 'RecordCompletionsBodyCompletionsItem', 'RecordCompletionsResponse', 'RecordCompletionsResponse2', 'ReopenTaskResponse', 'Section', 'Task', 'TaskDue', 'TaskPriority', 'User']

type FileContent = str | bytes | PathLike[str]

AddCommentBody = TypedDict(
    'AddCommentBody',
    {
    'task_id': NotRequired["str"],
    'project_id': NotRequired["str"],
    'body': NotRequired["str"],
    'attachment_ids': NotRequired["list[str]"],
    },
)

AddCommentResponse = TypedDict(
    'AddCommentResponse',
    {
    'id': "str",
    },
)

AddFileBody = TypedDict(
    'AddFileBody',
    {
    'file': "FileContent",
    },
)

AddFileResponse = TypedDict(
    'AddFileResponse',
    {
    'id': "str",
    },
)

AddLabelBody = TypedDict(
    'AddLabelBody',
    {
    'name': "str",
    },
)

AddLabelResponse = TypedDict(
    'AddLabelResponse',
    {
    'id': "str",
    },
)

AddProjectBody = TypedDict(
    'AddProjectBody',
    {
    'name': "str",
    'description': NotRequired["str"],
    'color': NotRequired["str"],
    'parent_id': NotRequired["str"],
    'team_id': NotRequired["str"],
    },
)

AddProjectResponse = TypedDict(
    'AddProjectResponse',
    {
    'id': "str",
    },
)

AddSectionBody = TypedDict(
    'AddSectionBody',
    {
    'project_id': "str",
    'name': "str",
    },
)

AddSectionResponse = TypedDict(
    'AddSectionResponse',
    {
    'id': "str",
    },
)

AddTaskBody = TypedDict(
    'AddTaskBody',
    {
    'line': NotRequired["str"],
    'title': NotRequired["str"],
    'description': NotRequired["str"],
    'priority': NotRequired["AddTaskBodyPriority"],
    'labels': NotRequired["list[str]"],
    'due': NotRequired["str | None"],
    'deadline': NotRequired["str | None"],
    'duration_minutes': NotRequired["int | None"],
    'assignee_id': NotRequired["str | None"],
    'project_id': NotRequired["str"],
    'section_id': NotRequired["str | None"],
    'parent_id': NotRequired["str | None"],
    },
)

type AddTaskBodyPriority = Literal[1, 2, 3, 4]
"""1 is the most urgent, 4 is none"""

AddTaskResponse = TypedDict(
    'AddTaskResponse',
    {
    'id': "str",
    },
)

Attachment = TypedDict(
    'Attachment',
    {
    'id': "str",
    'name': "str",
    'type': "str",
    'size': "int",
    },
)

Comment = TypedDict(
    'Comment',
    {
    'id': "str",
    'task_id': "str | None",
    'project_id': "str | None",
    'author_id': "str | None",
    'author_name': "str | None",
    'body': "str",
    'attachments': "list[Attachment]",
    'created_at': "str",
    'updated_at': "str",
    },
)

CompleteTaskBody = TypedDict(
    'CompleteTaskBody',
    {
    'on': NotRequired["str"],
    },
)

CompleteTaskResponse = TypedDict(
    'CompleteTaskResponse',
    {
    'id': "str",
    },
)

EditCommentBody = TypedDict(
    'EditCommentBody',
    {
    'body': "str",
    },
)

EditCommentResponse = TypedDict(
    'EditCommentResponse',
    {
    'id': "str",
    },
)

EditProjectBody = TypedDict(
    'EditProjectBody',
    {
    'name': NotRequired["str"],
    'description': NotRequired["str"],
    'color': NotRequired["str"],
    'favorite': NotRequired["bool"],
    'archived': NotRequired["bool"],
    },
)

EditProjectResponse = TypedDict(
    'EditProjectResponse',
    {
    'id': "str",
    },
)

EditSectionBody = TypedDict(
    'EditSectionBody',
    {
    'name': "str",
    },
)

EditSectionResponse = TypedDict(
    'EditSectionResponse',
    {
    'id': "str",
    },
)

EditTaskBody = TypedDict(
    'EditTaskBody',
    {
    'title': NotRequired["str"],
    'description': NotRequired["str"],
    'priority': NotRequired["EditTaskBodyPriority"],
    'labels': NotRequired["list[str]"],
    'due': NotRequired["str | None"],
    'deadline': NotRequired["str | None"],
    'duration_minutes': NotRequired["int | None"],
    'assignee_id': NotRequired["str | None"],
    'project_id': NotRequired["str"],
    'section_id': NotRequired["str | None"],
    'parent_id': NotRequired["str | None"],
    'add_labels': NotRequired["list[str]"],
    'remove_labels': NotRequired["list[str]"],
    },
)

type EditTaskBodyPriority = Literal[1, 2, 3, 4]
"""1 is the most urgent, 4 is none"""

EditTaskResponse = TypedDict(
    'EditTaskResponse',
    {
    'id': "str",
    },
)

Error = TypedDict(
    'Error',
    {
    'error': "ErrorError",
    },
)

ErrorError = TypedDict(
    'ErrorError',
    {
    'code': "str",
    'message': "str",
    },
)

Label = TypedDict(
    'Label',
    {
    'id': "str",
    'name': "str",
    'color': "str",
    'team_id': "str | None",
    'favorite': "bool",
    },
)

ListCommentsResponse = TypedDict(
    'ListCommentsResponse',
    {
    'items': "list[Comment]",
    'next_cursor': "str | None",
    },
)

ListLabelsResponse = TypedDict(
    'ListLabelsResponse',
    {
    'items': "list[Label]",
    'next_cursor': "str | None",
    },
)

ListProjectsResponse = TypedDict(
    'ListProjectsResponse',
    {
    'items': "list[Project]",
    'next_cursor': "str | None",
    },
)

ListSectionsResponse = TypedDict(
    'ListSectionsResponse',
    {
    'items': "list[Section]",
    'next_cursor': "str | None",
    },
)

ListTasksResponse = TypedDict(
    'ListTasksResponse',
    {
    'items': "list[Task]",
    'next_cursor': "str | None",
    },
)

type ListTasksStatus = Literal['open', 'completed', 'all']

Project = TypedDict(
    'Project',
    {
    'id': "str",
    'name': "str",
    'description': "str",
    'color': "str",
    'parent_id': "str | None",
    'team_id': "str | None",
    'is_inbox': "bool",
    'favorite': "bool",
    'archived': "bool",
    'open_tasks': "int",
    'members': "list[ProjectMembersItem]",
    'created_at': "str",
    'updated_at': "str",
    },
)

ProjectMembersItem = TypedDict(
    'ProjectMembersItem',
    {
    'id': "str",
    'name': "str",
    },
)

RecordCompletionsBody = TypedDict(
    'RecordCompletionsBody',
    {
    'completions': "list[RecordCompletionsBodyCompletionsItem]",
    },
)

RecordCompletionsBodyCompletionsItem = TypedDict(
    'RecordCompletionsBodyCompletionsItem',
    {
    'on': NotRequired["str"],
    'at': NotRequired["str"],
    'by': NotRequired["str"],
    },
)

RecordCompletionsResponse = TypedDict(
    'RecordCompletionsResponse',
    {
    'id': "str",
    'recorded': "int",
    'skipped': "int",
    },
)

RecordCompletionsResponse2 = TypedDict(
    'RecordCompletionsResponse2',
    {
    'id': "str",
    },
)

ReopenTaskResponse = TypedDict(
    'ReopenTaskResponse',
    {
    'id': "str",
    },
)

Section = TypedDict(
    'Section',
    {
    'id': "str",
    'project_id': "str",
    'name': "str",
    'created_at': "str",
    'updated_at': "str",
    },
)

Task = TypedDict(
    'Task',
    {
    'id': "str",
    'title': "str",
    'description': "str",
    'project_id': "str",
    'project_name': "str",
    'section_id': "str | None",
    'section_name': "str | None",
    'parent_id': "str | None",
    'priority': "TaskPriority",
    'labels': "list[str]",
    'assignee_id': "str | None",
    'assignee_name': "str | None",
    'comment_count': "int",
    'due': "TaskDue | None",
    'deadline': "str | None",
    'duration_minutes': "int | None",
    'completed_at': "str | None",
    'created_at': "str",
    'updated_at': "str",
    },
)

TaskDue = TypedDict(
    'TaskDue',
    {
    'date': "str",
    'time': "str | None",
    'repeats': "bool",
    'text': "str",
    },
)
"""The day it is planned for"""

type TaskPriority = Literal[1, 2, 3, 4]
"""1 is the most urgent, 4 is none"""

User = TypedDict(
    'User',
    {
    'id': "str",
    'name': "str",
    'time_zone': "str",
    'inbox_id': "str",
    },
)
