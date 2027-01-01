"""Files on comments, such as images: `files get` saves one, and `files add` takes a path."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from codapact.core.errors import CodapactError

_GETS_FILE = "get_file"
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


class _Save:
    """Writes the answer of `files get` to a file, and says so in its place."""

    def __init__(self, target: str | None, needs_target: bool) -> None:
        self._target = None if target is None else Path(target)
        self._needs_target = needs_target

    def before(self, operation: Any, arguments: dict[str, Any]) -> dict[str, Any]:
        """Refuse what cannot work before anything is sent."""
        if operation.name != _GETS_FILE:
            if self._target is not None:
                raise CodapactError("--save is only for `files get`")
        elif self._target is None:
            if self._needs_target:
                raise CodapactError("this is a file, not text: say where to put it with --save FILE")
        elif self._target.exists():
            raise CodapactError(f"{self._target} is already there: choose another name")
        elif not self._target.absolute().parent.is_dir():
            raise CodapactError(f"there is no folder {self._target.absolute().parent}")
        return arguments

    def after(self, _operation: Any, result: Any) -> Any:
        """Write the file."""
        if self._target is None or not isinstance(result, bytes):
            return result
        try:
            file = self._target.open("xb")  # never over a file that came meanwhile
            try:
                with file:
                    file.write(result)
            except BaseException:
                self._target.unlink(missing_ok=True)  # no half a file under that name
                raise
        except OSError as error:
            raise CodapactError(f"could not write {self._target}: {error.strerror}") from error
        return {"saved": str(self._target.absolute()), "size": len(result)}


class Files:
    """Adds `--save FILE`, and paths for `files add`."""

    def __init__(self, runtime: Any) -> None:
        self._runtime = runtime

    def add_options(self, group: Any, hidden: bool) -> None:
        """The option."""
        group.add_argument(
            "--save",
            metavar="FILE",
            default=argparse.SUPPRESS,
            help=argparse.SUPPRESS if hidden else "write what `files get` returns to this new file",
        )

    def hooks(self, args: argparse.Namespace) -> tuple[_Add | _Save, ...]:
        """Read and write files for this call; a model that calls through MCP cannot."""
        if getattr(args, "builtin", None) == "mcp":
            return ()
        raw = self._runtime.output_format(args) == "raw"
        dry = bool(getattr(args, "dry_run", False))
        return (
            _Add(must_exist=not dry),
            _Save(getattr(args, "save", None), needs_target=not raw and not dry),
        )

    def notes(self) -> tuple[str, ...]:
        """How to use it."""
        return (
            "Images and other files are on comments, under `attachments`. "
            "`files get ATTACHMENT_ID --save shot.png` writes one to a new file, which you can then open.",
            "To add one, `files add --file shot.png` gives its `id`; then "
            "`comments add --task-id TASK_ID --attachment-ids ID --body TEXT` puts it on a new comment. "
            "Repeat `--attachment-ids` for more files. Comments that exist cannot get files.",
        )


def extension(runtime: Any) -> Files:
    """Make the extension."""
    return Files(runtime)
