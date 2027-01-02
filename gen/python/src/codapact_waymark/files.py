"""Files on comments, such as images: `files add` takes a path, and agents learn how both ways work."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from codapact.core.errors import CodapactError

_ADDS_FILE = "add_file"
_MOST_MB = 25  # the server hangs up on more, which would read as a broken connection


class _Add:
    """Takes the path of a file for the file, with or without `@` before it."""

    def __init__(self, must_exist: bool) -> None:
        self._must_exist = must_exist

    def before(self, operation: Any, arguments: dict[str, Any]) -> dict[str, Any]:
        """Open what a plain path names, rather than send the path as text."""
        body = arguments.get("body")
        if operation.name != _ADDS_FILE or not isinstance(body, dict):
            return arguments
        name = body.get("file")
        if not isinstance(name, str | Path):
            return arguments
        path = Path(name)
        if not path.is_file():
            if not self._must_exist:
                return arguments
            raise CodapactError(f"there is no file {path.absolute()}")
        if path.stat().st_size > _MOST_MB * 1024 * 1024:
            raise CodapactError(f"{path} is too large: Waymark takes files up to {_MOST_MB} MB")
        return {**arguments, "body": {**body, "file": path}}


class Files:
    """Adds paths for `files add`."""

    def hooks(self, args: argparse.Namespace) -> tuple[_Add, ...]:
        """Read files for this call; a model that calls through MCP cannot."""
        if getattr(args, "builtin", None) == "mcp":
            return ()
        return (_Add(must_exist=not getattr(args, "dry_run", False)),)

    def notes(self) -> tuple[str, ...]:
        """How to use them."""
        return (
            "Images and other files are on comments, under `attachments`. "
            "`files get ATTACHMENT_ID --save shot.png` writes one to a new file, which you can then open.",
            "To add one, `files add --file shot.png` gives its `id`; then "
            "`comments add --task-id TASK_ID --attachment-ids ID --body TEXT` puts it on a new comment. "
            "Repeat `--attachment-ids` for more files. Comments that exist cannot get files.",
        )


def extension(_runtime: Any) -> Files:
    """Make the extension, which needs nothing from the runtime."""
    return Files()
