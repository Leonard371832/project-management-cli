
from rich.console import Console
from rich.table import Table

console = Console()

def show_users(users):
    """Print users in a table. """

    if not users: 
        console.print("[yellow]No users found.[/yellow]")
        return 

    table = Table(title="Users", show_header=True, header_style="body cyan")
    table.add_column("ID", style="dim", width=6)
    table.add_column("Name", style="bold")
    table.add_column("Email")
    table.add_column("Projects", justify="right")

    for user in users: 
        table.add_row(str(user.id), user.name, user.email, str(len(user.project_ids)))
    console.print(table)

def show_projects(projects, user_map):

    """Print projects in a table"""
    if not projects: 
        console.print("[yellow]No projects found.[/yellow]")
        return 

    table = Table(title="Projects", show_header=True, header_style="bold magenta")
    table.add_column("ID", style="dim", width=6)
    table.add_column("Title", style="bold")
    table.add_column("Owner")
    table.add_column("Due Date")
    table.add_column("Tasks", justify="right")

    for proj in projects: 
        owner_name = user_map.get(proj.owner_id, f"User #{proj.owner_id}")
        due = proj.due_date or "None"
        table.add_row(str(proj.id), proj.title, owner_name, due, str(len(proj.task_ids)))
    console.print(table)

def show_tasks(tasks, project_map):
    """Print tasks with colored statuses."""

    if not tasks:
        console.print("[yellow]No tasks found.[/yellow]")
        return

    colors = {
        "Complete": "[bold green]Complete[/bold green]",
        "In Progress": "[bold yellow]In Progress[/bold yellow]",
        "Pending": "[bold red]Pending[/bold red]",
    }

    table = Table(title="Tasks", show_header=True, header_style="bold blue")
    table.add_column("ID", style="dim", width=6)
    table.add_column("Title", style="bold")
    table.add_column("Project")
    table.add_column("Status")
    table.add_column("Assigned To")
    table.add_column("Contributors")

    for task in tasks:
        proj_title = project_map.get(task.project_id, f"Project #{task.project_id}")
        status_text = colors.get(task.status, task.status)
        contributors = ", ".join(task.contributors) if task.contributors else "None"
        table.add_row(str(task.id), task.title, proj_title, status_text, task.assigned_to, contributors)
    console.print(table)





    





