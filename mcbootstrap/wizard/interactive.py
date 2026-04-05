"""Interactive wizard for server setup"""
from rich.console import Console
from rich.prompt import Prompt, Confirm
from rich.panel import Panel

console = Console()


def ask_mode() -> str:
    """
    Ask user for deployment mode.

    Returns:
        "local" or "vm"
    """
    console.print("\n[bold cyan]🎮 Minecraft Server Setup[/bold cyan]\n")

    console.print("Where are you installing?")
    console.print("  [cyan]1)[/cyan] Local machine (desktop/laptop)")
    console.print("  [cyan]2)[/cyan] Remote server/VM (AWS, VPS, etc.)")

    while True:
        choice = Prompt.ask("\nSelect option", choices=["1", "2"], default="1")

        if choice == "1":
            mode = "local"
            break
        elif choice == "2":
            mode = "vm"
            console.print("[green]✓[/green] VM mode enabled")
            break

    return mode


def ask_mc_version() -> str:
    """
    Ask user for Minecraft version.

    Returns:
        Minecraft version string
    """
    console.print()
    default_version = "1.21.1"

    while True:
        version = Prompt.ask(
            "Minecraft version",
            default=default_version
        )

        # Basic validation
        if version and len(version.split(".")) >= 2:
            return version
        else:
            console.print("[red]✗[/red] Invalid version format. Use format like '1.21.1'")


def ask_ram() -> str:
    """
    Ask user for RAM allocation.

    Returns:
        RAM string (e.g., "4G")
    """
    console.print("\nRAM allocation?")
    console.print("  [cyan]1)[/cyan] 2GB (small, 1-5 players)")
    console.print("  [cyan]2)[/cyan] 4GB (medium, 5-15 players)")
    console.print("  [cyan]3)[/cyan] 8GB (large, 15+ players)")
    console.print("  [cyan]4)[/cyan] Custom")

    while True:
        choice = Prompt.ask("\nSelect option", choices=["1", "2", "3", "4"], default="2")

        if choice == "1":
            return "2G"
        elif choice == "2":
            return "4G"
        elif choice == "3":
            return "8G"
        elif choice == "4":
            while True:
                custom = Prompt.ask("Enter RAM amount (e.g., 6G, 3072M)")
                # Validate format
                import re
                if re.match(r'^\d+[GM]$', custom.upper()):
                    return custom.upper()
                else:
                    console.print("[red]✗[/red] Invalid format. Use format like '4G' or '2048M'")


def run_wizard() -> dict:
    """
    Run interactive setup wizard.

    Returns:
        Dictionary with user choices
    """
    mode = ask_mode()
    mc_version = ask_mc_version()
    ram = ask_ram()

    console.print()
    console.print(Panel(
        f"[bold]Configuration:[/bold]\n\n"
        f"Mode: [cyan]{mode}[/cyan]\n"
        f"Minecraft: [cyan]{mc_version}[/cyan]\n"
        f"RAM: [cyan]{ram}[/cyan]",
        title="Summary",
        border_style="cyan"
    ))

    if not Confirm.ask("\nProceed with setup?", default=True):
        console.print("[yellow]Setup cancelled[/yellow]")
        exit(0)

    return {
        "mode": mode,
        "mc_version": mc_version,
        "ram": ram,
        "mods_enabled": True  # Default to true for v1
    }
