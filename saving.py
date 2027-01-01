"""Saves files that Waymark sends, such as images on comments: `--save FILE`."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from codapact.core.errors import CodapactError

_GETS_FILE = "get_file"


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


class Saving:
    """Adds `--save FILE`."""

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

    def hooks(self, args: argparse.Namespace) -> tuple[_Save, ...]:
        """Save what this call gets; a model that calls through MCP cannot write files."""
        if getattr(args, "builtin", None) == "mcp":
            return ()
        raw = self._runtime.output_format(args) == "raw"
        dry = bool(getattr(args, "dry_run", False))
        return (_Save(getattr(args, "save", None), needs_target=not raw and not dry),)

    def notes(self) -> tuple[str, ...]:
        """How to use it."""
        return (
            "Images and other files are on comments, under `attachments`. "
            "`files get ATTACHMENT_ID --save shot.png` writes one to a new file, which you can then open.",
        )


def extension(runtime: Any) -> Saving:
    """Make the extension."""
    return Saving(runtime)
