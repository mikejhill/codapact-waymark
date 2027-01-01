"""Command line interface generated from the command model. Do not edit."""

# ruff: noqa: E501
from __future__ import annotations

import argparse
from collections.abc import Sequence
from typing import Any

from codapact.runtime.cli import (
    CliRuntime,
    binary_value,
    compact,
    integer,
    json_present,
)

from .client import Client
from .client import _model as _api_model

RUNTIME = CliRuntime(program='codapact-waymark', env_prefix='WAYMARK', version='0.1.0', distribution='codapact-waymark', api_name='Waymark API', api_version='1.30.0', model=_api_model, auth_plugin='', auth_config={'token': {'docs': 'In Waymark, open Settings > Integrations and make a token. Choose Read Only unless you want to change tasks. It is shown once, with the commands that set up this tool.', 'check': 'get_user', 'labels': {'secret': 'Token'}}}, extensions=('codapact_waymark.tips:extension', 'codapact_waymark.files:extension'), skill='codapact_waymark')
RAW = argparse.RawDescriptionHelpFormatter



def _run_comments__list(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'task_id': args.p_task_id, 'project_id': args.p_project_id, 'limit': args.p_limit, 'cursor': args.p_cursor})
    if args.all:
        return client.comments.list_iter(**kwargs, max_items=args.max_items)
    return client.comments.list(**kwargs)


def _run_comments__add(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'task_id': args.p_task_id, 'project_id': args.p_project_id, 'body': args.p_body, 'attachment_ids': args.p_attachment_ids})
    return client.comments.add(**kwargs)


def _run_comments__delete(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    RUNTIME.confirm(args, 'comments delete')
    return client.comments.delete(**kwargs)


def _run_comments__edit(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'body': args.p_body})
    return client.comments.edit(**kwargs)


def _run_files__add(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'file': args.p_file})
    return client.files.add(**kwargs)


def _run_files__get(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.files.get(**kwargs)


def _run_labels__list(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'limit': args.p_limit, 'cursor': args.p_cursor})
    if args.all:
        return client.labels.list_iter(**kwargs, max_items=args.max_items)
    return client.labels.list(**kwargs)


def _run_labels__add(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'name': args.p_name})
    return client.labels.add(**kwargs)


def _run_labels__delete(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    RUNTIME.confirm(args, 'labels delete')
    return client.labels.delete(**kwargs)


def _run_projects__list(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'limit': args.p_limit, 'cursor': args.p_cursor})
    if args.all:
        return client.projects.list_iter(**kwargs, max_items=args.max_items)
    return client.projects.list(**kwargs)


def _run_projects__add(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'name': args.p_name, 'description': args.p_description, 'color': args.p_color, 'parent_id': args.p_parent_id, 'team_id': args.p_team_id})
    return client.projects.add(**kwargs)


def _run_projects__get(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.projects.get(**kwargs)


def _run_projects__delete(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    RUNTIME.confirm(args, 'projects delete')
    return client.projects.delete(**kwargs)


def _run_projects__edit(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'name': args.p_name, 'description': args.p_description, 'color': args.p_color, 'favorite': args.p_favorite, 'archived': args.p_archived})
    return client.projects.edit(**kwargs)


def _run_sections__list(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'project_id': args.p_project_id, 'limit': args.p_limit, 'cursor': args.p_cursor})
    if args.all:
        return client.sections.list_iter(**kwargs, max_items=args.max_items)
    return client.sections.list(**kwargs)


def _run_sections__add(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'project_id': args.p_project_id, 'name': args.p_name})
    return client.sections.add(**kwargs)


def _run_sections__delete(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    RUNTIME.confirm(args, 'sections delete')
    return client.sections.delete(**kwargs)


def _run_sections__edit(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'name': args.p_name})
    return client.sections.edit(**kwargs)


def _run_tasks__list(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'query': args.p_query, 'project_id': args.p_project_id, 'section_id': args.p_section_id, 'status': args.p_status, 'limit': args.p_limit, 'cursor': args.p_cursor})
    if args.all:
        return client.tasks.list_iter(**kwargs, max_items=args.max_items)
    return client.tasks.list(**kwargs)


def _run_tasks__add(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({'line': args.p_line, 'title': args.p_title, 'description': args.p_description, 'priority': args.p_priority, 'labels': args.p_labels, 'due': args.p_due, 'deadline': args.p_deadline, 'duration_minutes': args.p_duration_minutes, 'assignee_id': args.p_assignee_id, 'project_id': args.p_project_id, 'section_id': args.p_section_id, 'parent_id': args.p_parent_id})
    return client.tasks.add(**kwargs)


def _run_tasks__get(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.tasks.get(**kwargs)


def _run_tasks__delete(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    RUNTIME.confirm(args, 'tasks delete')
    return client.tasks.delete(**kwargs)


def _run_tasks__edit(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'title': args.p_title, 'description': args.p_description, 'priority': args.p_priority, 'labels': args.p_labels, 'due': args.p_due, 'deadline': args.p_deadline, 'duration_minutes': args.p_duration_minutes, 'assignee_id': args.p_assignee_id, 'project_id': args.p_project_id, 'section_id': args.p_section_id, 'parent_id': args.p_parent_id, 'add_labels': args.p_add_labels, 'remove_labels': args.p_remove_labels})
    return client.tasks.edit(**kwargs)


def _run_tasks__complete(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'on': args.p_on})
    return client.tasks.complete(**kwargs)


def _run_tasks__record_completions(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None), 'completions': args.p_completions})
    return client.tasks.record_completions(**kwargs)


def _run_tasks__reopen(client: Client, args: argparse.Namespace) -> Any:
    RUNTIME.require(args, 'p_id', 'ID (or --id)')
    kwargs = compact({'id': getattr(args, 'p_id', None)})
    return client.tasks.reopen(**kwargs)


def _run_user__get(client: Client, args: argparse.Namespace) -> Any:
    kwargs = compact({})
    return client.user.get(**kwargs)

def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser."""
    common = argparse.ArgumentParser(add_help=False)
    RUNTIME.add_global_options(common, hidden=True)
    common_query = argparse.ArgumentParser(add_help=False)
    RUNTIME.add_global_options(common_query, hidden=True, shadow=('query',))
    parser = RUNTIME.parser(
        description='Work with your tasks from scripts and other apps. Make a token in Waymark\nunder Integrations.',
        epilog="credentials:\n  token: set WAYMARK_TOKEN, WAYMARK_TOKEN_COMMAND, or run 'codapact-waymark auth login'",
        examples=['codapact-waymark files get ID', 'codapact-waymark comments list --all --max-items 100 -o jsonl'],
    )
    commands = parser.add_subparsers(dest="command", metavar="COMMAND", required=True)
    g_comments = commands.add_parser('comments', help='add, delete, edit, list', description="Run 'codapact-waymark comments COMMAND --help' for a command's options and examples.")
    g_comments_commands = g_comments.add_subparsers(dest="g_comments", metavar="COMMAND", required=True)
    c = g_comments_commands.add_parser('list', parents=[common], help='List comments, oldest first: every one you can see, or those of one task or project', description='Needs a token with the scope `tasks:read`.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-waymark comments list', 'codapact-waymark comments list --all --max-items 100 -o jsonl']), formatter_class=RAW)
    c.add_argument('--task-id', dest='p_task_id', metavar='TASK_ID', help='Only those on this task')
    c.add_argument('--project-id', dest='p_project_id', metavar='PROJECT_ID', help='Only those on this project')
    c.add_argument('--limit', dest='p_limit', type=integer, metavar='LIMIT', help='The most to send in one page (default: 100)')
    c.add_argument('--cursor', dest='p_cursor', metavar='CURSOR', help='Where the page before said the next one starts')
    RUNTIME.add_paging_options(c)
    c.set_defaults(handler=_run_comments__list, flags={'task_id': '--task-id', 'project_id': '--project-id', 'limit': '--limit', 'cursor': '--cursor'}, meta={'read_only': True, 'destructive': False, 'paginated': True, 'deprecated': False, 'operation': 'list_comments'})
    c = g_comments_commands.add_parser('add', parents=[common], help='Add a comment, with or without files, to a task or a project', description='Needs a token with the scope `tasks:write`.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-waymark comments add --task-id TASK_ID', 'codapact-waymark comments add --task-id TASK_ID --dry-run']), formatter_class=RAW)
    c.add_argument('--task-id', dest='p_task_id', metavar='TASK_ID', help='The task to comment on. Send this or `projectId`')
    c.add_argument('--project-id', dest='p_project_id', metavar='PROJECT_ID', help='The project to comment on. Send this or `taskId`')
    c.add_argument('--body', dest='p_body', metavar='BODY', help='The text, in Markdown. Only a comment with files can do without')
    c.add_argument('--attachment-ids', dest='p_attachment_ids', action="append", metavar='ATTACHMENT_IDS', help='The `id` of each file to attach, as `addFile` gave it or as another comment lists it')
    c.set_defaults(handler=_run_comments__add, flags={'body.task_id': '--task-id', 'body.project_id': '--project-id', 'body.body': '--body', 'body.attachment_ids': '--attachment-ids'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'add_comment', 'requires_one_of': [['--task-id', '--project-id', '--body', '--attachment-ids']]})
    c = g_comments_commands.add_parser('delete', parents=[common], help='Move a comment to the trash, where it stays for 30 days', description='Needs a token with the scope `delete`.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-waymark comments delete ID --dry-run', 'codapact-waymark comments delete ID --yes']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_comments__delete, flags={'id': '--id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'delete_comment'})
    c = g_comments_commands.add_parser('edit', parents=[common], help='Change a comment you wrote', description='Needs a token with the scope `tasks:write`.', usage='%(prog)s ID --body BODY [options]', epilog=RUNTIME.command_epilog(['codapact-waymark comments edit ID --body BODY', 'codapact-waymark comments edit ID --body BODY --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--body', dest='p_body', metavar='BODY', required=True)
    c.set_defaults(handler=_run_comments__edit, flags={'id': '--id', 'body.body': '--body'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'edit_comment'})
    g_files = commands.add_parser('files', help='add, get', description="Run 'codapact-waymark files COMMAND --help' for a command's options and examples.")
    g_files_commands = g_files.add_subparsers(dest="g_files", metavar="COMMAND", required=True)
    c = g_files_commands.add_parser('add', parents=[common], help='Add a file; then attach it with its id to a new comment, or it is removed after a day', description='Needs a token with the scope `tasks:write`.', usage='%(prog)s --file FILE [options]', epilog=RUNTIME.command_epilog(['codapact-waymark files add --file FILE', 'codapact-waymark files add --file FILE --dry-run']), formatter_class=RAW)
    c.add_argument('--file', dest='p_file', type=binary_value, metavar='FILE', required=True, help='The file, with its name, up to 25 MB')
    c.set_defaults(handler=_run_files__add, flags={'body.file': '--file'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'add_file'})
    c = g_files_commands.add_parser('get', parents=[common], help='Get a file attached to a comment, such as an image', description='Needs a token with the scope `tasks:read`.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-waymark files get ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_files__get, flags={'id': '--id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_file'})
    g_labels = commands.add_parser('labels', help='add, delete, list', description="Run 'codapact-waymark labels COMMAND --help' for a command's options and examples.")
    g_labels_commands = g_labels.add_subparsers(dest="g_labels", metavar="COMMAND", required=True)
    c = g_labels_commands.add_parser('list', parents=[common], help='List labels, oldest first', description='Needs a token with the scope `projects:read`.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-waymark labels list', 'codapact-waymark labels list --all --max-items 100 -o jsonl']), formatter_class=RAW)
    c.add_argument('--limit', dest='p_limit', type=integer, metavar='LIMIT', help='The most to send in one page (default: 100)')
    c.add_argument('--cursor', dest='p_cursor', metavar='CURSOR', help='Where the page before said the next one starts')
    RUNTIME.add_paging_options(c)
    c.set_defaults(handler=_run_labels__list, flags={'limit': '--limit', 'cursor': '--cursor'}, meta={'read_only': True, 'destructive': False, 'paginated': True, 'deprecated': False, 'operation': 'list_labels'})
    c = g_labels_commands.add_parser('add', parents=[common], help='Add a label, or get the one that already has the name', description='Needs a token with the scope `projects:write`.', usage='%(prog)s --name NAME [options]', epilog=RUNTIME.command_epilog(['codapact-waymark labels add --name NAME', 'codapact-waymark labels add --name NAME --dry-run']), formatter_class=RAW)
    c.add_argument('--name', dest='p_name', metavar='NAME', required=True)
    c.set_defaults(handler=_run_labels__add, flags={'body.name': '--name'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'add_label'})
    c = g_labels_commands.add_parser('delete', parents=[common], help='Move a label to the trash, where it stays for 30 days', description='Needs a token with the scope `delete`.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-waymark labels delete ID --dry-run', 'codapact-waymark labels delete ID --yes']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_labels__delete, flags={'id': '--id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'delete_label'})
    g_projects = commands.add_parser('projects', help='add, delete, edit, … (5 commands)', description="Run 'codapact-waymark projects COMMAND --help' for a command's options and examples.")
    g_projects_commands = g_projects.add_subparsers(dest="g_projects", metavar="COMMAND", required=True)
    c = g_projects_commands.add_parser('list', parents=[common], help='List projects, oldest first, each with its number of open tasks (sub-tasks not counted)', description='Needs a token with the scope `projects:read`.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-waymark projects list', 'codapact-waymark projects list --all --max-items 100 -o jsonl']), formatter_class=RAW)
    c.add_argument('--limit', dest='p_limit', type=integer, metavar='LIMIT', help='The most to send in one page (default: 100)')
    c.add_argument('--cursor', dest='p_cursor', metavar='CURSOR', help='Where the page before said the next one starts')
    RUNTIME.add_paging_options(c)
    c.set_defaults(handler=_run_projects__list, flags={'limit': '--limit', 'cursor': '--cursor'}, meta={'read_only': True, 'destructive': False, 'paginated': True, 'deprecated': False, 'operation': 'list_projects'})
    c = g_projects_commands.add_parser('add', parents=[common], help='Add a project', description='Needs a token with the scope `projects:write`.', usage='%(prog)s --name NAME [options]', epilog=RUNTIME.command_epilog(['codapact-waymark projects add --name NAME', 'codapact-waymark projects add --name NAME --dry-run']), formatter_class=RAW)
    c.add_argument('--name', dest='p_name', metavar='NAME', required=True)
    c.add_argument('--description', dest='p_description', metavar='DESCRIPTION')
    c.add_argument('--color', dest='p_color', metavar='COLOR')
    c.add_argument('--parent-id', dest='p_parent_id', metavar='PARENT_ID')
    c.add_argument('--team-id', dest='p_team_id', metavar='TEAM_ID')
    c.set_defaults(handler=_run_projects__add, flags={'body.name': '--name', 'body.description': '--description', 'body.color': '--color', 'body.parent_id': '--parent-id', 'body.team_id': '--team-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'add_project'})
    c = g_projects_commands.add_parser('get', parents=[common], help='Show a project', description='Needs a token with the scope `projects:read`.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-waymark projects get ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_projects__get, flags={'id': '--id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_project'})
    c = g_projects_commands.add_parser('delete', parents=[common], help='Move a project to the trash, where it stays for 30 days', description='Needs a token with the scope `delete`.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-waymark projects delete ID --dry-run', 'codapact-waymark projects delete ID --yes']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_projects__delete, flags={'id': '--id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'delete_project'})
    c = g_projects_commands.add_parser('edit', parents=[common], help='Change, archive, or bring back a project', description='Needs a token with the scope `projects:write`.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-waymark projects edit ID --name NAME', 'codapact-waymark projects edit ID --name NAME --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--name', dest='p_name', metavar='NAME')
    c.add_argument('--description', dest='p_description', metavar='DESCRIPTION')
    c.add_argument('--color', dest='p_color', metavar='COLOR')
    c.add_argument('--favorite', dest='p_favorite', action=argparse.BooleanOptionalAction)
    c.add_argument('--archived', dest='p_archived', action=argparse.BooleanOptionalAction)
    c.set_defaults(handler=_run_projects__edit, flags={'id': '--id', 'body.name': '--name', 'body.description': '--description', 'body.color': '--color', 'body.favorite': '--favorite', 'body.archived': '--archived'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'edit_project', 'requires_one_of': [['--name', '--description', '--color', '--favorite', '--archived']]})
    g_sections = commands.add_parser('sections', help='add, delete, edit, list', description="Run 'codapact-waymark sections COMMAND --help' for a command's options and examples.")
    g_sections_commands = g_sections.add_subparsers(dest="g_sections", metavar="COMMAND", required=True)
    c = g_sections_commands.add_parser('list', parents=[common], help='List sections, oldest first', description='Needs a token with the scope `projects:read`.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-waymark sections list', 'codapact-waymark sections list --all --max-items 100 -o jsonl']), formatter_class=RAW)
    c.add_argument('--project-id', dest='p_project_id', metavar='PROJECT_ID', help='Only what is in this project')
    c.add_argument('--limit', dest='p_limit', type=integer, metavar='LIMIT', help='The most to send in one page (default: 100)')
    c.add_argument('--cursor', dest='p_cursor', metavar='CURSOR', help='Where the page before said the next one starts')
    RUNTIME.add_paging_options(c)
    c.set_defaults(handler=_run_sections__list, flags={'project_id': '--project-id', 'limit': '--limit', 'cursor': '--cursor'}, meta={'read_only': True, 'destructive': False, 'paginated': True, 'deprecated': False, 'operation': 'list_sections'})
    c = g_sections_commands.add_parser('add', parents=[common], help='Add a section to a project', description='Needs a token with the scope `projects:write`.', usage='%(prog)s --project-id PROJECT_ID --name NAME [options]', epilog=RUNTIME.command_epilog(['codapact-waymark sections add --project-id PROJECT_ID --name NAME', 'codapact-waymark sections add --project-id PROJECT_ID --name NAME --dry-run']), formatter_class=RAW)
    c.add_argument('--project-id', dest='p_project_id', metavar='PROJECT_ID', required=True)
    c.add_argument('--name', dest='p_name', metavar='NAME', required=True)
    c.set_defaults(handler=_run_sections__add, flags={'body.project_id': '--project-id', 'body.name': '--name'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'add_section'})
    c = g_sections_commands.add_parser('delete', parents=[common], help='Move a section to the trash, where it stays for 30 days', description='Needs a token with the scope `delete`.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-waymark sections delete ID --dry-run', 'codapact-waymark sections delete ID --yes']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_sections__delete, flags={'id': '--id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'delete_section'})
    c = g_sections_commands.add_parser('edit', parents=[common], help='Rename a section', description='Needs a token with the scope `projects:write`.', usage='%(prog)s ID --name NAME [options]', epilog=RUNTIME.command_epilog(['codapact-waymark sections edit ID --name NAME', 'codapact-waymark sections edit ID --name NAME --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--name', dest='p_name', metavar='NAME', required=True)
    c.set_defaults(handler=_run_sections__edit, flags={'id': '--id', 'body.name': '--name'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'edit_section'})
    g_tasks = commands.add_parser('tasks', help='add, complete, delete, … (8 commands)', description="Run 'codapact-waymark tasks COMMAND --help' for a command's options and examples.")
    g_tasks_commands = g_tasks.add_subparsers(dest="g_tasks", metavar="COMMAND", required=True)
    c = g_tasks_commands.add_parser('list', parents=[common_query], help='List tasks, oldest first', description='Needs a token with the scope `tasks:read`.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-waymark tasks list', 'codapact-waymark tasks list --all --max-items 100 -o jsonl'], ('query',)), formatter_class=RAW)
    c.add_argument('--query', dest='p_query', metavar='QUERY', help='A query as in the app, such as `(today | overdue) & #Home & !@errand`. Combine with `&`, `|`, `!`, and brackets. Dates: `today`, `overdue`, `no date`, `recurring`, `date: friday`, `date before: 2027-03-01`, `date after: yesterday` (both leave out the day itself), `deadline before: 2027-03-01`, `no deadline`, `created after: yesterday`; `next 7 days` is today and the 6 days after it, and what is overdue. Places: `#Project`, `##Project` with the projects inside it, `/Section`. Labels: `@label`, `no labels`. Names may hold `*` for any text. Priority: `p1` is the most urgent, to `p4` for none. People: `+Name`, `+me`, `unassigned`. Text: `search: word` looks in titles, descriptions, and comments, not in the names of projects or sections. Others: `subtask`, `focus`')
    c.add_argument('--project-id', dest='p_project_id', metavar='PROJECT_ID', help='Only what is in this project')
    c.add_argument('--section-id', dest='p_section_id', metavar='SECTION_ID', help='Only what is in this section')
    c.add_argument('--status', dest='p_status', choices=['open', 'completed', 'all'], help='Open tasks, completed ones, or both (default: open)')
    c.add_argument('--limit', dest='p_limit', type=integer, metavar='LIMIT', help='The most to send in one page (default: 100)')
    c.add_argument('--cursor', dest='p_cursor', metavar='CURSOR', help='Where the page before said the next one starts')
    RUNTIME.add_paging_options(c)
    c.set_defaults(handler=_run_tasks__list, flags={'query': '--query', 'project_id': '--project-id', 'section_id': '--section-id', 'status': '--status', 'limit': '--limit', 'cursor': '--cursor'}, meta={'read_only': True, 'destructive': False, 'paginated': True, 'deprecated': False, 'operation': 'list_tasks', 'shadows': ['query']})
    c = g_tasks_commands.add_parser('add', parents=[common], help='Add a task from a task line, or from fields', description='Needs a token with the scope `tasks:write`.', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-waymark tasks add --line LINE', 'codapact-waymark tasks add --line LINE --dry-run']), formatter_class=RAW)
    c.add_argument('--line', dest='p_line', metavar='LINE', help='A task line, such as `Pay rent every 1st #Home @bills p1`. Send this or `title`')
    c.add_argument('--title', dest='p_title', metavar='TITLE', help='A title taken as it is. Send this or `line`')
    c.add_argument('--description', dest='p_description', metavar='DESCRIPTION', help='The text under the title, in Markdown; replaces what was there. To add a remark, add a comment')
    c.add_argument('--priority', dest='p_priority', type=integer, choices=[1, 2, 3, 4], help='1 is the most urgent, 4 is none')
    c.add_argument('--labels', dest='p_labels', action="append", metavar='LABELS', help='Every label it has, without @; replaces the rest. A new name makes a new label')
    g = c.add_mutually_exclusive_group(required=False)
    g.add_argument('--due', dest='p_due', metavar='DUE', help="A date in words: `tomorrow 9am`, `2027-03-01`, `next friday`, `every 1st 9am`, `every 3 months`, `every mon starting mar 1`. Counted from today in the account's time zone; a repeating one begins at the next day that fits, which may be today, unless it says when. Null clears it")
    RUNTIME.add_clear_option(c, g, '--clear-due', 'p_due', '--due')
    g = c.add_mutually_exclusive_group(required=False)
    g.add_argument('--deadline', dest='p_deadline', metavar='DEADLINE', help='The last day it can be done, as `2027-03-01`')
    RUNTIME.add_clear_option(c, g, '--clear-deadline', 'p_deadline', '--deadline')
    g = c.add_mutually_exclusive_group(required=False)
    g.add_argument('--duration-minutes', dest='p_duration_minutes', type=integer, metavar='DURATION_MINUTES', help='How long it takes')
    RUNTIME.add_clear_option(c, g, '--clear-duration-minutes', 'p_duration_minutes', '--duration-minutes')
    g = c.add_mutually_exclusive_group(required=False)
    g.add_argument('--assignee-id', dest='p_assignee_id', metavar='ASSIGNEE_ID', help='Who does it: one of the `members` of its project')
    RUNTIME.add_clear_option(c, g, '--clear-assignee-id', 'p_assignee_id', '--assignee-id')
    c.add_argument('--project-id', dest='p_project_id', metavar='PROJECT_ID', help='The project to put it in')
    g = c.add_mutually_exclusive_group(required=False)
    g.add_argument('--section-id', dest='p_section_id', metavar='SECTION_ID', help='The section to put it in, which also sets its project')
    RUNTIME.add_clear_option(c, g, '--clear-section-id', 'p_section_id', '--section-id')
    g = c.add_mutually_exclusive_group(required=False)
    g.add_argument('--parent-id', dest='p_parent_id', metavar='PARENT_ID', help='The task to make it a sub-task of, which also sets its project and section')
    RUNTIME.add_clear_option(c, g, '--clear-parent-id', 'p_parent_id', '--parent-id')
    c.set_defaults(handler=_run_tasks__add, flags={'body.line': '--line', 'body.title': '--title', 'body.description': '--description', 'body.priority': '--priority', 'body.labels': '--labels', 'body.due': '--due', 'body.deadline': '--deadline', 'body.duration_minutes': '--duration-minutes', 'body.assignee_id': '--assignee-id', 'body.project_id': '--project-id', 'body.section_id': '--section-id', 'body.parent_id': '--parent-id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'add_task', 'requires_one_of': [['--line', '--title', '--description', '--priority', '--labels', '--due', '--deadline', '--duration-minutes', '--assignee-id', '--project-id', '--section-id', '--parent-id']]})
    c = g_tasks_commands.add_parser('get', parents=[common], help='Show a task', description='Needs a token with the scope `tasks:read`.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-waymark tasks get ID']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_tasks__get, flags={'id': '--id'}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_task'})
    c = g_tasks_commands.add_parser('delete', parents=[common], help='Move a task to the trash, where it stays for 30 days', description='Needs a token with the scope `delete`.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-waymark tasks delete ID --dry-run', 'codapact-waymark tasks delete ID --yes']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    RUNTIME.add_confirm_option(c)
    c.set_defaults(handler=_run_tasks__delete, flags={'id': '--id'}, meta={'read_only': False, 'destructive': True, 'paginated': False, 'deprecated': False, 'operation': 'delete_task'})
    c = g_tasks_commands.add_parser('edit', parents=[common], help='Change or move a task; fields left out stay as they are', description='Needs a token with the scope `tasks:write`.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-waymark tasks edit ID --title TITLE', 'codapact-waymark tasks edit ID --title TITLE --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--title', dest='p_title', metavar='TITLE')
    c.add_argument('--description', dest='p_description', metavar='DESCRIPTION', help='The text under the title, in Markdown; replaces what was there. To add a remark, add a comment')
    c.add_argument('--priority', dest='p_priority', type=integer, choices=[1, 2, 3, 4], help='1 is the most urgent, 4 is none')
    c.add_argument('--labels', dest='p_labels', action="append", metavar='LABELS', help='Every label it has, without @; replaces the rest. A new name makes a new label')
    g = c.add_mutually_exclusive_group(required=False)
    g.add_argument('--due', dest='p_due', metavar='DUE', help="A date in words: `tomorrow 9am`, `2027-03-01`, `next friday`, `every 1st 9am`, `every 3 months`, `every mon starting mar 1`. Counted from today in the account's time zone; a repeating one begins at the next day that fits, which may be today, unless it says when. Null clears it")
    RUNTIME.add_clear_option(c, g, '--clear-due', 'p_due', '--due')
    g = c.add_mutually_exclusive_group(required=False)
    g.add_argument('--deadline', dest='p_deadline', metavar='DEADLINE', help='The last day it can be done, as `2027-03-01`')
    RUNTIME.add_clear_option(c, g, '--clear-deadline', 'p_deadline', '--deadline')
    g = c.add_mutually_exclusive_group(required=False)
    g.add_argument('--duration-minutes', dest='p_duration_minutes', type=integer, metavar='DURATION_MINUTES', help='How long it takes')
    RUNTIME.add_clear_option(c, g, '--clear-duration-minutes', 'p_duration_minutes', '--duration-minutes')
    g = c.add_mutually_exclusive_group(required=False)
    g.add_argument('--assignee-id', dest='p_assignee_id', metavar='ASSIGNEE_ID', help='Who does it: one of the `members` of its project')
    RUNTIME.add_clear_option(c, g, '--clear-assignee-id', 'p_assignee_id', '--assignee-id')
    c.add_argument('--project-id', dest='p_project_id', metavar='PROJECT_ID', help='The project to put it in')
    g = c.add_mutually_exclusive_group(required=False)
    g.add_argument('--section-id', dest='p_section_id', metavar='SECTION_ID', help='The section to put it in, which also sets its project')
    RUNTIME.add_clear_option(c, g, '--clear-section-id', 'p_section_id', '--section-id')
    g = c.add_mutually_exclusive_group(required=False)
    g.add_argument('--parent-id', dest='p_parent_id', metavar='PARENT_ID', help='The task to make it a sub-task of, which also sets its project and section')
    RUNTIME.add_clear_option(c, g, '--clear-parent-id', 'p_parent_id', '--parent-id')
    c.add_argument('--add-labels', dest='p_add_labels', action="append", metavar='ADD_LABELS', help='Labels to add to those it has, without @. A new name makes a new label. Not together with `labels`')
    c.add_argument('--remove-labels', dest='p_remove_labels', action="append", metavar='REMOVE_LABELS', help='Labels to take off, without @; the rest stay. Not together with `labels`')
    c.set_defaults(handler=_run_tasks__edit, flags={'id': '--id', 'body.title': '--title', 'body.description': '--description', 'body.priority': '--priority', 'body.labels': '--labels', 'body.due': '--due', 'body.deadline': '--deadline', 'body.duration_minutes': '--duration-minutes', 'body.assignee_id': '--assignee-id', 'body.project_id': '--project-id', 'body.section_id': '--section-id', 'body.parent_id': '--parent-id', 'body.add_labels': '--add-labels', 'body.remove_labels': '--remove-labels'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'edit_task', 'requires_one_of': [['--title', '--description', '--priority', '--labels', '--due', '--deadline', '--duration-minutes', '--assignee-id', '--project-id', '--section-id', '--parent-id', '--add-labels', '--remove-labels']]})
    c = g_tasks_commands.add_parser('complete', parents=[common], help='Complete a task; a repeating one moves to its next date', description='Needs a token with the scope `tasks:write`.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-waymark tasks complete ID', 'codapact-waymark tasks complete ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--on', dest='p_on', metavar='ON', help="The day it was done, today or earlier in the account's time zone. A repeating task goes on from there.")
    c.set_defaults(handler=_run_tasks__complete, flags={'id': '--id', 'body.on': '--on'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'complete_task'})
    c = g_tasks_commands.add_parser('record-completions', parents=[common], help='Record when a task was done in the past; only its history and the count in Progress change', description='Needs a token with the scope `tasks:write`.', usage='%(prog)s ID --completions @completions.json [options]', epilog=RUNTIME.command_epilog(['codapact-waymark tasks record-completions ID --completions @completions.json', 'codapact-waymark tasks record-completions ID --completions @completions.json --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.add_argument('--completions', dest='p_completions', type=json_present, metavar="JSON", required=True, help='JSON array of objects with on, at, by. Schema: codapact-waymark describe tasks record-completions')
    c.set_defaults(handler=_run_tasks__record_completions, flags={'id': '--id', 'body.completions': '--completions'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'record_completions'})
    c = g_tasks_commands.add_parser('reopen', parents=[common], help='Reopen a completed task', description='Needs a token with the scope `tasks:write`.', usage='%(prog)s ID [options]', epilog=RUNTIME.command_epilog(['codapact-waymark tasks reopen ID', 'codapact-waymark tasks reopen ID --dry-run']), formatter_class=RAW)
    c.add_argument('p_id', metavar='ID', nargs='?', default=argparse.SUPPRESS)
    c.add_argument('--id', dest='p_id', default=argparse.SUPPRESS, metavar='ID', help='same as ID')
    c.set_defaults(handler=_run_tasks__reopen, flags={'id': '--id'}, meta={'read_only': False, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'reopen_task'})
    g_user = commands.add_parser('user', help='get', description="Run 'codapact-waymark user COMMAND --help' for a command's options and examples.")
    g_user_commands = g_user.add_subparsers(dest="g_user", metavar="COMMAND", required=True)
    c = g_user_commands.add_parser('get', parents=[common], help='Show whose token this is', description='Show whose token this is', usage='%(prog)s [options]', epilog=RUNTIME.command_epilog(['codapact-waymark user get']), formatter_class=RAW)
    c.set_defaults(handler=_run_user__get, flags={}, meta={'read_only': True, 'destructive': False, 'paginated': False, 'deprecated': False, 'operation': 'get_user'})
    RUNTIME.add_builtins(commands)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Parse arguments, run one command, and return the exit code."""
    return RUNTIME.main(
        build_parser, lambda options: Client(**options), _api_model, argv
    )
