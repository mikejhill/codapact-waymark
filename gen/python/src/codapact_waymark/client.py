"""Client generated from the library surface. Do not edit."""

# ruff: noqa: E501
from __future__ import annotations

import builtins
from collections.abc import Iterator, Mapping, Sequence
from functools import cache
from importlib.resources import files
from os import PathLike
from typing import Any, cast

from codapact.runtime import (
    AuthProvider,
    Middleware,
    RuntimeClient,
    Transport,
    load_model,
)
from codapact.runtime.arguments import UNSET, Unset, call_args

from . import types as _t

PROTOCOLS: dict[str, Any] = {}
"""Custom protocol handlers (``module:attribute``) this client registers by default."""


@cache
def _model() -> Any:
    return load_model(files(__package__).joinpath("_model.json"))


class _CommentsResource:
    """Operations under ``comments``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def list(self, *, task_id: str | Unset = UNSET, project_id: str | Unset = UNSET, limit: int | Unset = UNSET, cursor: str | Unset = UNSET) -> _t.ListCommentsResponse:
        """
        List comments, oldest first: every one you can see, or those of one task or project

        Needs a token with the scope `tasks:read`.
        """
        return cast('_t.ListCommentsResponse', self._runtime.call('list_comments', call_args({'task_id': task_id, 'project_id': project_id, 'limit': limit, 'cursor': cursor})))

    def list_iter(self, *, task_id: str | Unset = UNSET, project_id: str | Unset = UNSET, limit: int | Unset = UNSET, cursor: str | Unset = UNSET, max_items: int | None = None) -> Iterator[_t.Comment]:
        """Iterate every item across pages of ``list``."""
        return cast("Iterator[_t.Comment]", self._runtime.paginate('list_comments', call_args({'task_id': task_id, 'project_id': project_id, 'limit': limit, 'cursor': cursor}), max_items=max_items))

    def add(self, *, task_id: str | Unset = UNSET, project_id: str | Unset = UNSET, body: str | Unset = UNSET, attachment_ids: builtins.list[str] | Unset = UNSET) -> _t.Comment:
        """
        Add a comment, with or without files, to a task or a project

        Needs a token with the scope `tasks:write`.
        """
        return cast('_t.Comment', self._runtime.call('add_comment', call_args({}, {'body': {'task_id': task_id, 'project_id': project_id, 'body': body, 'attachment_ids': attachment_ids}})))

    def delete(self, *, id: str) -> None:
        """
        Move a comment to the trash, where it stays for 30 days

        Needs a token with the scope `delete`.
        """
        self._runtime.call('delete_comment', call_args({'id': id}))

    def edit(self, *, id: str, body: str) -> _t.Comment:
        """
        Change a comment you wrote

        Needs a token with the scope `tasks:write`.
        """
        return cast('_t.Comment', self._runtime.call('edit_comment', call_args({'id': id}, {'body': {'body': body}}, required=frozenset({'body'}))))

class _FilesResource:
    """Operations under ``files``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def add(self, *, file: str | bytes | PathLike[str]) -> _t.Attachment:
        """
        Add a file; then attach it with its id to a new comment, or it is removed after a day

        Needs a token with the scope `tasks:write`.
        """
        return cast('_t.Attachment', self._runtime.call('add_file', call_args({}, {'body': {'file': file}}, required=frozenset({'body'}))))

    def get(self, *, id: str) -> str | bytes | PathLike[str]:
        """
        Get a file attached to a comment, such as an image

        Needs a token with the scope `tasks:read`.
        """
        return cast('str | bytes | PathLike[str]', self._runtime.call('get_file', call_args({'id': id})))

class _LabelsResource:
    """Operations under ``labels``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def list(self, *, limit: int | Unset = UNSET, cursor: str | Unset = UNSET) -> _t.ListLabelsResponse:
        """
        List labels, oldest first

        Needs a token with the scope `projects:read`.
        """
        return cast('_t.ListLabelsResponse', self._runtime.call('list_labels', call_args({'limit': limit, 'cursor': cursor})))

    def list_iter(self, *, limit: int | Unset = UNSET, cursor: str | Unset = UNSET, max_items: int | None = None) -> Iterator[_t.Label]:
        """Iterate every item across pages of ``list``."""
        return cast("Iterator[_t.Label]", self._runtime.paginate('list_labels', call_args({'limit': limit, 'cursor': cursor}), max_items=max_items))

    def add(self, *, name: str) -> _t.Label:
        """
        Add a label, or get the one that already has the name

        Needs a token with the scope `projects:write`.
        """
        return cast('_t.Label', self._runtime.call('add_label', call_args({}, {'body': {'name': name}}, required=frozenset({'body'}))))

    def delete(self, *, id: str) -> None:
        """
        Move a label to the trash, where it stays for 30 days

        Needs a token with the scope `delete`.
        """
        self._runtime.call('delete_label', call_args({'id': id}))

class _ProjectsResource:
    """Operations under ``projects``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def list(self, *, limit: int | Unset = UNSET, cursor: str | Unset = UNSET) -> _t.ListProjectsResponse:
        """
        List projects, oldest first, each with its number of open tasks (sub-tasks not counted)

        Needs a token with the scope `projects:read`.
        """
        return cast('_t.ListProjectsResponse', self._runtime.call('list_projects', call_args({'limit': limit, 'cursor': cursor})))

    def list_iter(self, *, limit: int | Unset = UNSET, cursor: str | Unset = UNSET, max_items: int | None = None) -> Iterator[_t.Project]:
        """Iterate every item across pages of ``list``."""
        return cast("Iterator[_t.Project]", self._runtime.paginate('list_projects', call_args({'limit': limit, 'cursor': cursor}), max_items=max_items))

    def add(self, *, name: str, description: str | Unset = UNSET, color: str | Unset = UNSET, parent_id: str | Unset = UNSET, team_id: str | Unset = UNSET) -> _t.Project:
        """
        Add a project

        Needs a token with the scope `projects:write`.
        """
        return cast('_t.Project', self._runtime.call('add_project', call_args({}, {'body': {'name': name, 'description': description, 'color': color, 'parent_id': parent_id, 'team_id': team_id}}, required=frozenset({'body'}))))

    def get(self, *, id: str) -> _t.Project:
        """
        Show a project

        Needs a token with the scope `projects:read`.
        """
        return cast('_t.Project', self._runtime.call('get_project', call_args({'id': id})))

    def delete(self, *, id: str) -> None:
        """
        Move a project to the trash, where it stays for 30 days

        Needs a token with the scope `delete`.
        """
        self._runtime.call('delete_project', call_args({'id': id}))

    def edit(self, *, id: str, name: str | Unset = UNSET, description: str | Unset = UNSET, color: str | Unset = UNSET, favorite: bool | Unset = UNSET, archived: bool | Unset = UNSET) -> _t.Project:
        """
        Change, archive, or bring back a project

        Needs a token with the scope `projects:write`.
        """
        return cast('_t.Project', self._runtime.call('edit_project', call_args({'id': id}, {'body': {'name': name, 'description': description, 'color': color, 'favorite': favorite, 'archived': archived}})))

class _SectionsResource:
    """Operations under ``sections``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def list(self, *, project_id: str | Unset = UNSET, limit: int | Unset = UNSET, cursor: str | Unset = UNSET) -> _t.ListSectionsResponse:
        """
        List sections, oldest first

        Needs a token with the scope `projects:read`.
        """
        return cast('_t.ListSectionsResponse', self._runtime.call('list_sections', call_args({'project_id': project_id, 'limit': limit, 'cursor': cursor})))

    def list_iter(self, *, project_id: str | Unset = UNSET, limit: int | Unset = UNSET, cursor: str | Unset = UNSET, max_items: int | None = None) -> Iterator[_t.Section]:
        """Iterate every item across pages of ``list``."""
        return cast("Iterator[_t.Section]", self._runtime.paginate('list_sections', call_args({'project_id': project_id, 'limit': limit, 'cursor': cursor}), max_items=max_items))

    def add(self, *, project_id: str, name: str) -> _t.Section:
        """
        Add a section to a project

        Needs a token with the scope `projects:write`.
        """
        return cast('_t.Section', self._runtime.call('add_section', call_args({}, {'body': {'project_id': project_id, 'name': name}}, required=frozenset({'body'}))))

    def delete(self, *, id: str) -> None:
        """
        Move a section to the trash, where it stays for 30 days

        Needs a token with the scope `delete`.
        """
        self._runtime.call('delete_section', call_args({'id': id}))

    def edit(self, *, id: str, name: str) -> _t.Section:
        """
        Rename a section

        Needs a token with the scope `projects:write`.
        """
        return cast('_t.Section', self._runtime.call('edit_section', call_args({'id': id}, {'body': {'name': name}}, required=frozenset({'body'}))))

class _TasksResource:
    """Operations under ``tasks``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def list(self, *, query: str | Unset = UNSET, project_id: str | Unset = UNSET, section_id: str | Unset = UNSET, status: _t.ListTasksStatus | Unset = UNSET, limit: int | Unset = UNSET, cursor: str | Unset = UNSET) -> _t.ListTasksResponse:
        """
        List tasks, oldest first

        Needs a token with the scope `tasks:read`.
        """
        return cast('_t.ListTasksResponse', self._runtime.call('list_tasks', call_args({'query': query, 'project_id': project_id, 'section_id': section_id, 'status': status, 'limit': limit, 'cursor': cursor})))

    def list_iter(self, *, query: str | Unset = UNSET, project_id: str | Unset = UNSET, section_id: str | Unset = UNSET, status: _t.ListTasksStatus | Unset = UNSET, limit: int | Unset = UNSET, cursor: str | Unset = UNSET, max_items: int | None = None) -> Iterator[_t.Task]:
        """Iterate every item across pages of ``list``."""
        return cast("Iterator[_t.Task]", self._runtime.paginate('list_tasks', call_args({'query': query, 'project_id': project_id, 'section_id': section_id, 'status': status, 'limit': limit, 'cursor': cursor}), max_items=max_items))

    def add(self, *, line: str | Unset = UNSET, title: str | Unset = UNSET, description: str | Unset = UNSET, priority: _t.AddTaskBodyPriority | Unset = UNSET, labels: builtins.list[str] | Unset = UNSET, due: str | None | Unset = UNSET, deadline: str | None | Unset = UNSET, duration_minutes: int | None | Unset = UNSET, assignee_id: str | None | Unset = UNSET, project_id: str | Unset = UNSET, section_id: str | None | Unset = UNSET, parent_id: str | None | Unset = UNSET) -> _t.Task:
        """
        Add a task from a task line, or from fields

        Needs a token with the scope `tasks:write`.
        """
        return cast('_t.Task', self._runtime.call('add_task', call_args({}, {'body': {'line': line, 'title': title, 'description': description, 'priority': priority, 'labels': labels, 'due': due, 'deadline': deadline, 'duration_minutes': duration_minutes, 'assignee_id': assignee_id, 'project_id': project_id, 'section_id': section_id, 'parent_id': parent_id}})))

    def get(self, *, id: str) -> _t.Task:
        """
        Show a task

        Needs a token with the scope `tasks:read`.
        """
        return cast('_t.Task', self._runtime.call('get_task', call_args({'id': id})))

    def delete(self, *, id: str) -> None:
        """
        Move a task to the trash, where it stays for 30 days

        Needs a token with the scope `delete`.
        """
        self._runtime.call('delete_task', call_args({'id': id}))

    def edit(self, *, id: str, title: str | Unset = UNSET, description: str | Unset = UNSET, priority: _t.EditTaskBodyPriority | Unset = UNSET, labels: builtins.list[str] | Unset = UNSET, due: str | None | Unset = UNSET, deadline: str | None | Unset = UNSET, duration_minutes: int | None | Unset = UNSET, assignee_id: str | None | Unset = UNSET, project_id: str | Unset = UNSET, section_id: str | None | Unset = UNSET, parent_id: str | None | Unset = UNSET, add_labels: builtins.list[str] | Unset = UNSET, remove_labels: builtins.list[str] | Unset = UNSET) -> _t.Task:
        """
        Change or move a task; fields left out stay as they are

        Needs a token with the scope `tasks:write`.
        """
        return cast('_t.Task', self._runtime.call('edit_task', call_args({'id': id}, {'body': {'title': title, 'description': description, 'priority': priority, 'labels': labels, 'due': due, 'deadline': deadline, 'duration_minutes': duration_minutes, 'assignee_id': assignee_id, 'project_id': project_id, 'section_id': section_id, 'parent_id': parent_id, 'add_labels': add_labels, 'remove_labels': remove_labels}})))

    def complete(self, *, id: str, on: str | Unset = UNSET) -> _t.Task:
        """
        Complete a task; a repeating one moves to its next date

        Needs a token with the scope `tasks:write`.
        """
        return cast('_t.Task', self._runtime.call('complete_task', call_args({'id': id}, {'body': {'on': on}})))

    def record_completions(self, *, id: str, completions: builtins.list[_t.RecordCompletionsBodyCompletionsItem]) -> _t.RecordCompletionsResponse:
        """
        Record when a task was done in the past; only its history and the count in Progress change

        Needs a token with the scope `tasks:write`.
        """
        return cast('_t.RecordCompletionsResponse', self._runtime.call('record_completions', call_args({'id': id}, {'body': {'completions': completions}}, required=frozenset({'body'}))))

    def reopen(self, *, id: str) -> _t.Task:
        """
        Reopen a completed task

        Needs a token with the scope `tasks:write`.
        """
        return cast('_t.Task', self._runtime.call('reopen_task', call_args({'id': id})))

class _UserResource:
    """Operations under ``user``."""

    def __init__(self, runtime: RuntimeClient) -> None:
        self._runtime = runtime

    def get(self) -> _t.User:
        """Show whose token this is"""
        return cast('_t.User', self._runtime.call('get_user', call_args({})))


class Client:
    """
    Waymark API client.

    Default base URL: https://your-domain.example/api/v1
    """

    def __init__(
        self,
        *,
        base_url: str | None = None,
        auth: AuthProvider | None = None,
        transport: Transport | None = None,
        middleware: Sequence[Middleware] | None = None,
        validate: bool = True,
        timeout: float = 30.0,
        allow_private: bool = False,
        response_validation: str = "strict",
        proxy: str | None = None,
        protocols: Mapping[str, Any] | None = None,
        hooks: Sequence[Any] = (),
        insecure: bool = False,
        server_fingerprints: Mapping[str, str] | None = None,
    ) -> None:
        self._runtime = RuntimeClient(
            _model(),
            base_url=base_url,
            auth=auth,
            transport=transport,
            middleware=middleware,
            validate=validate,
            timeout=timeout,
            allow_private=allow_private,
            response_validation=response_validation,
            proxy=proxy,
            protocols={**PROTOCOLS, **(protocols or {})},
            hooks=hooks,
            insecure=insecure,
            server_fingerprints=server_fingerprints,
        )
        self.comments = _CommentsResource(self._runtime)
        self.files = _FilesResource(self._runtime)
        self.labels = _LabelsResource(self._runtime)
        self.projects = _ProjectsResource(self._runtime)
        self.sections = _SectionsResource(self._runtime)
        self.tasks = _TasksResource(self._runtime)
        self.user = _UserResource(self._runtime)
