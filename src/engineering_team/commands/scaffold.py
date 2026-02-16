"""Scaffold command for engineering-team CLI."""

from pathlib import Path
from typing import Optional

import typer
from rich.console import Console

from ..ui.prompts import prompt_project_name


console = Console()

GITIGNORE_TEMPLATE = """\
# Dependencies
node_modules/
.venv/

# Python
__pycache__/
*.pyc
dist/
build/

# IDE
.idea/
.vscode/

# OS
.DS_Store

# Environment
.env

# Engineering Team
engineering-team.db
"""

APPS_YAML_TEMPLATE = """\
# List repositories to clone into apps/
# Examples:
#   apps:
#     - url: https://github.com/org/repo.git
#     - url: https://github.com/org/repo.git
#       branch: develop
#     - url: git@github.com:org/repo.git
#       name: custom-dir-name
apps: []
"""


def scaffold_command(
    parent_dir: Optional[Path] = typer.Option(
        None,
        "--dir",
        "-d",
        help="Parent directory to create project in (defaults to current directory)",
    ),
) -> None:
    """Create a new project workspace with standard directory structure."""
    if parent_dir is None:
        parent_dir = Path.cwd()

    project_name = prompt_project_name()
    project_dir = parent_dir / project_name

    if project_dir.exists():
        console.print(
            f"[red]Error: Directory '{project_name}' already exists in {parent_dir}[/red]"
        )
        raise typer.Exit(1)

    # Create directories
    (project_dir / "apps").mkdir(parents=True)
    (project_dir / "plans").mkdir()
    (project_dir / "docs").mkdir()
    (project_dir / ".claude").mkdir()

    # Create files
    (project_dir / ".mcp.json").write_text("{}\n")
    (project_dir / ".gitignore").write_text(GITIGNORE_TEMPLATE)
    (project_dir / "apps.yaml").write_text(APPS_YAML_TEMPLATE)

    console.print(f"\n[bold green]Created project '{project_name}'[/bold green]\n")
    console.print("  [dim]" + str(project_dir) + "[/dim]")
    console.print("  ├── apps/")
    console.print("  ├── plans/")
    console.print("  ├── docs/")
    console.print("  ├── .claude/")
    console.print("  ├── .mcp.json")
    console.print("  ├── .gitignore")
    console.print("  └── apps.yaml")

    console.print("\n[bold]Next steps:[/bold]")
    console.print(f"  1. [cyan]cd {project_name}[/cyan]")
    console.print("  2. [cyan]engineering-team init[/cyan] to configure agents and skills")
    console.print(
        "  3. Edit [cyan]apps.yaml[/cyan] and run "
        "[cyan]engineering-team clone[/cyan] to clone repositories"
    )
