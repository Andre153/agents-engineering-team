"""Clone command for engineering-team CLI."""

import re
import subprocess
from pathlib import Path
from typing import Optional

import typer
import yaml
from rich.console import Console

from ..core.schema import AppEntry, AppsConfig


console = Console()


def _derive_dir_name(app: AppEntry) -> str:
    """Derive a directory name from an app entry."""
    if app.name:
        return app.name

    url = app.url.rstrip("/")

    # Remove .git suffix
    if url.endswith(".git"):
        url = url[:-4]

    # Handle SSH URLs like git@github.com:org/repo
    ssh_match = re.search(r"[:/]([^/]+)$", url)
    if ssh_match:
        return ssh_match.group(1)

    # Fallback: last path segment
    return url.rsplit("/", 1)[-1]


def clone_command(
    project_dir: Optional[Path] = typer.Option(
        None,
        "--dir",
        "-d",
        help="Project directory (defaults to current directory)",
    ),
) -> None:
    """Clone repositories listed in apps.yaml into the apps/ directory."""
    if project_dir is None:
        project_dir = Path.cwd()

    apps_yaml = project_dir / "apps.yaml"
    if not apps_yaml.exists():
        console.print(
            "[red]Error: No apps.yaml found.[/red]\n"
            "Run [cyan]engineering-team scaffold[/cyan] first, or create apps.yaml manually."
        )
        raise typer.Exit(1)

    # Parse apps.yaml
    raw = yaml.safe_load(apps_yaml.read_text())
    if raw is None:
        raw = {}

    try:
        config = AppsConfig.model_validate(raw)
    except Exception as e:
        console.print(f"[red]Error: Invalid apps.yaml: {e}[/red]")
        raise typer.Exit(1)

    if not config.apps:
        console.print("[yellow]No apps listed in apps.yaml. Nothing to clone.[/yellow]")
        raise typer.Exit(0)

    apps_dir = project_dir / "apps"
    apps_dir.mkdir(exist_ok=True)

    cloned = 0
    skipped = 0
    failed = 0

    for app in config.apps:
        dir_name = _derive_dir_name(app)
        dest = apps_dir / dir_name

        if dest.exists():
            console.print(f"  [yellow]skip[/yellow] {dir_name} (already exists)")
            skipped += 1
            continue

        cmd = ["git", "clone"]
        if app.branch:
            cmd += ["--branch", app.branch]
        cmd += [app.url, str(dest)]

        result = subprocess.run(cmd, capture_output=True, text=True)

        if result.returncode == 0:
            console.print(f"  [green]cloned[/green] {dir_name}")
            cloned += 1
        else:
            stderr = result.stderr.strip()
            console.print(f"  [red]failed[/red] {dir_name}: {stderr}")
            failed += 1

    # Summary
    parts = []
    if cloned:
        parts.append(f"{cloned} cloned")
    if skipped:
        parts.append(f"{skipped} skipped")
    if failed:
        parts.append(f"{failed} failed")

    console.print(f"\n[bold]{', '.join(parts)}[/bold]")

    if failed:
        raise typer.Exit(1)
