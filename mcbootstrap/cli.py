"""CLI entry point using Typer"""
import typer
from pathlib import Path
from rich.console import Console
from typing import Optional

from mcbootstrap.wizard.interactive import run_wizard
from mcbootstrap.core.java import detect_java, validate_java, get_java_install_instructions
from mcbootstrap.core.config import Config
from mcbootstrap.core.server import (
    install_fabric_server,
    accept_eula,
    generate_server_properties,
    generate_start_script,
    generate_stop_script,
    print_next_steps
)
from mcbootstrap.core.mods import download_mods
from mcbootstrap.utils.system import check_disk_space

app = typer.Typer(help="MCBootstrap - Minecraft Server Bootstrap CLI")
console = Console()


@app.command()
def setup(
    version: Optional[str] = typer.Option(None, "--version", help="Minecraft version"),
    ram: Optional[str] = typer.Option(None, "--ram", help="RAM allocation (e.g., 4G)"),
    mode: Optional[str] = typer.Option(None, "--mode", help="Deployment mode (local/vm)"),
    no_mods: bool = typer.Option(False, "--no-mods", help="Skip mod installation"),
    dry_run: bool = typer.Option(False, "--dry-run", help="Show what would happen without executing"),
):
    """Setup a new Minecraft server"""

    console.print("[bold cyan]MCBootstrap - Minecraft Server Setup[/bold cyan]\n")

    # Check disk space
    if not check_disk_space(Path.cwd()):
        console.print("[red]✗[/red] Insufficient disk space (need at least 500MB)")
        raise typer.Exit(1)

    # Load or create config
    config = Config()

    # Check if config exists and handle idempotency
    if config.exists():
        if not config.prompt_overwrite():
            console.print("[yellow]Setup cancelled[/yellow]")
            raise typer.Exit(0)

    # Get configuration from CLI args or wizard
    if version and ram and mode:
        # Use CLI arguments
        config_data = {
            "mode": mode,
            "mc_version": version,
            "ram": ram,
            "mods_enabled": not no_mods
        }
        console.print(f"[cyan]Mode:[/cyan] {mode}")
        console.print(f"[cyan]Minecraft:[/cyan] {version}")
        console.print(f"[cyan]RAM:[/cyan] {ram}")
    else:
        # Run interactive wizard
        config_data = run_wizard()
        if no_mods:
            config_data["mods_enabled"] = False

    if dry_run:
        console.print("\n[yellow]DRY RUN - No changes will be made[/yellow]\n")
        console.print("[bold]Would perform:[/bold]")
        console.print(f"  • Install Fabric server {config_data['mc_version']}")
        console.print(f"  • Configure for {config_data['mode']} mode")
        console.print(f"  • Allocate {config_data['ram']} RAM")
        if config_data['mods_enabled']:
            console.print("  • Download performance mods")
        console.print("  • Generate start/stop scripts")
        raise typer.Exit(0)

    # Validate Java
    console.print("\n[cyan]Checking Java installation...[/cyan]")
    java_installed, java_version = detect_java()
    is_valid, error_msg = validate_java(config_data["mc_version"], java_version)

    if not is_valid:
        console.print(f"[red]✗[/red] {error_msg}")
        console.print(get_java_install_instructions())
        raise typer.Exit(1)

    console.print(f"[green]✓[/green] Java {java_version} detected")

    # Install server
    install_dir = Path.cwd() / "server"

    if not install_fabric_server(config_data["mc_version"], install_dir):
        console.print("[red]✗[/red] Server installation failed")
        raise typer.Exit(1)

    # Accept EULA
    accept_eula(install_dir)

    # Generate server.properties
    generate_server_properties(install_dir, config_data["mode"])

    # Download mods if enabled
    if config_data["mods_enabled"]:
        profile_path = Path(__file__).parent.parent / "configs" / "mod_profiles" / "performance.json"
        mods_dir = install_dir / "mods"

        if profile_path.exists():
            download_mods(profile_path, config_data["mc_version"], mods_dir)
        else:
            console.print("[yellow]⚠[/yellow] Mod profile not found, skipping mods")

    # Generate start/stop scripts
    generate_start_script(install_dir, config_data["ram"], config_data["mode"])
    generate_stop_script(install_dir, config_data["mode"])

    # Save configuration
    for key, value in config_data.items():
        config.set(key, value)
    config.save()

    # Print next steps
    print_next_steps(install_dir, config_data["mode"])


@app.command()
def start():
    """Start the Minecraft server"""

    # Load config
    config = Config()
    if not config.load():
        console.print("[red]✗[/red] No configuration found. Run 'mcbootstrap setup' first.")
        raise typer.Exit(1)

    install_dir = Path.cwd() / "server"
    start_script = install_dir / "start.sh"

    if not start_script.exists():
        console.print("[red]✗[/red] Start script not found. Run 'mcbootstrap setup' first.")
        raise typer.Exit(1)

    console.print("[cyan]Starting Minecraft server...[/cyan]")
    console.print(f"[cyan]Run:[/cyan] cd {install_dir} && ./start.sh")

    # Change to server directory and run script
    import subprocess
    try:
        subprocess.run(["bash", str(start_script)], cwd=install_dir)
    except KeyboardInterrupt:
        console.print("\n[yellow]Server stopped[/yellow]")


@app.command()
def stop():
    """Stop the Minecraft server"""

    install_dir = Path.cwd() / "server"
    stop_script = install_dir / "stop.sh"

    if not stop_script.exists():
        console.print("[red]✗[/red] Stop script not found.")
        raise typer.Exit(1)

    console.print("[cyan]Stopping Minecraft server...[/cyan]")

    import subprocess
    subprocess.run(["bash", str(stop_script)], cwd=install_dir)


@app.command()
def update_mods():
    """Update installed mods to latest versions"""

    config = Config()
    if not config.load():
        console.print("[red]✗[/red] No configuration found.")
        raise typer.Exit(1)

    install_dir = Path.cwd() / "server"
    mods_dir = install_dir / "mods"

    from mcbootstrap.core.mods import update_mods as do_update
    do_update(mods_dir, config.get("mc_version"))


if __name__ == "__main__":
    app()
