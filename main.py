
import argparse 
import logging 
import sys

from models.project import Project 
from models.task import Task
from models.user import User
from utils.display import console, show_projects, show_tasks, show_users
from utils.storage import load_data, save_data
from utils.validators import parse_due_date

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[logging.FileHandler("app.log"), logging.StreamHandler(sys.stderr)],
)

def find_user(users, name):
    """Find a user by name , making it (case-insensitive)."""

    for user in users: 
        if user.name.lower() == name.strip().lower():
            return user
    return None

def find_project(projects, title):
    """Find a project by title """

    for project in projects: 
        if project.title.lower() == title.strip().lower():
            return project
    return None 

def find_task(tasks, title):
    """Find a task by title"""

    for task in tasks: 
        if task.title.lower() == title.strip().lower():
            return task
    return None

def build_parser():
    """Set up all CLI commands and arguments."""

    parser = argparse.ArgumentParser(description="Project Management CLI Tool")
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_add_user = subparsers.add_parser("add-user", help="Add a new user")
    p_add_user.add_argument("--name", required=True)
    p_add_user.add_argument("--email", required=True)

    subparsers.add_parser("list-users", help="List all users")

    p_add_proj = subparsers.add_parser("add-project", help="Add a project to a user")
    p_add_proj.add_argument("--user", required=True)
    p_add_proj.add_argument("--title", required=True)
    p_add_proj.add_argument("--description", default="")
    p_add_proj.add_argument("--due-date", default="")

    p_list_proj = subparsers.add_parser("list-projects", help="List projects")
    p_list_proj.add_argument("--user")

    p_edit_proj = subparsers.add_parser("edit-project", help="Edit a project")
    p_edit_proj.add_argument("--title", required=True)
    p_edit_proj.add_argument("--new-title")
    p_edit_proj.add_argument("--description")
    p_edit_proj.add_argument("--due-date")

    p_add_task = subparsers.add_parser("add-task", help="Add a task to a project")
    p_add_task.add_argument("--project", required=True)
    p_add_task.add_argument("--title", required=True)
    p_add_task.add_argument("--assigned-to", default="Unassigned")
    p_add_task.add_argument("--contributors", nargs="*", default=[])

    p_list_task = subparsers.add_parser("list-tasks", help="List tasks")
    p_list_task.add_argument("--project")

    p_complete = subparsers.add_parser("complete-task", help="Mark a task complete")
    p_complete.add_argument("--title", required=True)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        users, projects, tasks = load_data()
    except (ValueError, RuntimeError) as error:
        console.print(f"[bold red]Storage error:[/bold red] {error}")
        return 1

    user_map = {u.id: u.name for u in users}
    project_map = {p.id: p.title for p in projects}

    try:
        if args.command == "add-user":
            if find_user(users, args.name):
                console.print(f"[yellow]User '{args.name}' already exists.[/yellow]") 
                return 1

            user = User(args.name, args.email)
            users.append(user)
            save_data(users, projects, tasks)
            console.print(f"[green]Added user:[/green] {user}")

        elif args.command == "list-users":
            show_users(users)

        elif args.command == "add-project":
            owner = find_user(users, args.user)
            if not owner: 
                console.print(f"[red]User '{args.user}' not found.[/red]")
                return 1

            due = parse_due_date(args.due_date)
            project = Project(args.title, owner.id, args.description, due)
            owner.add_project(project.id)
            projects.append(project)
            save_data(users, projects, tasks)
            console.print(f"[green]Added project:[/green] {project}")

        elif args.command == "list-projects":
            shown = projects
            if args.user:
                owner = find_user(users, args.user)
                if not owner:
                    console.print(f"[red]User '{args.user}' not found.[/red]")
                    return 1
                
                shown = [p for p in projects if p.owner_id == owner.id]
            show_projects(shown, user_map)

        elif args.command == "edit-project":
            project = find_project(projects, args.title)
            if not project: 
                console.print(f"[red]Project '{args.title}' not found.[/red]")
                return 1
            if args.new_title: 
                project.title = args.new_title
            if args.description is not None:
                project.description = args.description
            if args.due_date is not None:
                project.due_date = parse_due_date(args.due_date)
            save_data(users, projects, tasks)
            console.print(f"[green]Updated project:[/green] {project}")

        elif args.command == "add-task":
            project = find_project(projects, args.project)
            if not project: 
                console.print(f"[red]Project '{args.project}' not found.[/red]")
                return 1
            task = Task(args.title, project.id, args.assigned_to, contributors=args.contributors)
            project.add_task(task.id)
            tasks.append(task)
            save_data(users, projects, tasks)
            console.print(f"[green]Added task:[/green] {task}")

        elif args.command == "list-tasks":
            shown = tasks
            if args.project: 
                project = find_project(projects, args.project)
                if not project:
                    console.print(f"[red]Project '{args.project}' not found.[/red]")
                    return 1
                shown = [t for t in tasks if t.project_id == project.id]
            show_tasks(shown, project_map)

        elif args.command == "complete-task":
            task = find_task(tasks, args.title)
            if not task: 
                console.print(f"[red]Task '{args.title}' not found.[/red]")
                return 1
            task.mark_complete()
            save_data(users, projects, tasks)
            console.print(f"[green]Completed task:[/green] {task}")

    except (ValueError, RuntimeError) as error:
        console.print(f"[bold red]Error:[/bold red] {error}")
        return 1

    return 0

if __name__ == "__main__":
    raise SystemExit(main())




            
                
            























    



























