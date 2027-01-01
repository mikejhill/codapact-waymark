"""Advice for agents that `describe` shows beside what Codapact says itself."""

from __future__ import annotations

from typing import Any

_TIPS = (
    "Find tasks with `tasks list --query`, which `describe tasks list` explains, rather than "
    "reading all of them. One query can hold several questions: "
    "`search: plumber | search: boiler`. Where every open task is needed, pick fields: "
    "`--all --pick id,title,project_name,section_name,due,priority`. `--status all` adds the completed ones.",
    "A task names its project and any section, and `comment_count` says whether it has comments. "
    "What a task waits for is often in them: `comments list --all` reads every comment.",
    "`projects list` counts the open tasks of each project, without sub-tasks.",
    "`tasks add`, `edit`, and `complete` answer with the task as it is afterwards, so it need "
    "not be read again.",
    "Completing a repeating task moves `due` to the next date and leaves `completed_at` null, "
    "until it has no more dates. That is how it looks when it worked.",
)


class Tips:
    """Adds the advice to the notes of `describe`."""

    def notes(self) -> tuple[str, ...]:
        """The lines to add."""
        return _TIPS


def extension(_runtime: Any) -> Tips:
    """Make the extension, which needs nothing from the runtime."""
    return Tips()
