"""Configuration management"""
import json
from pathlib import Path
from typing import Dict, Any, Optional
from rich.console import Console

console = Console()


class Config:
    """Manages server configuration"""

    def __init__(self, config_path: Path = Path("config.json")):
        self.config_path = config_path
        self.data: Dict[str, Any] = {}

    def load(self) -> bool:
        """Load configuration from file. Returns True if file exists."""
        if self.config_path.exists():
            with open(self.config_path, 'r') as f:
                self.data = json.load(f)
            return True
        return False

    def save(self) -> None:
        """Save configuration to file."""
        with open(self.config_path, 'w') as f:
            json.dump(self.data, f, indent=2)
        console.print(f"[green]✓[/green] Configuration saved to {self.config_path}")

    def set(self, key: str, value: Any) -> None:
        """Set a configuration value."""
        self.data[key] = value

    def get(self, key: str, default: Any = None) -> Any:
        """Get a configuration value."""
        return self.data.get(key, default)

    def exists(self) -> bool:
        """Check if config file exists."""
        return self.config_path.exists()

    def prompt_overwrite(self) -> bool:
        """Ask user if they want to overwrite existing config."""
        if not self.exists():
            return True

        console.print("[yellow]⚠[/yellow] Configuration already exists.")
        response = input("Overwrite existing configuration? (y/n): ").lower().strip()
        return response == 'y'


def get_mode_specific_settings(mode: str) -> Dict[str, Any]:
    """
    Get server.properties settings based on deployment mode.

    Args:
        mode: "local" or "vm"

    Returns:
        Dictionary of server.properties settings
    """
    base_settings = {
        "server-port": 25565,
        "max-players": 20,
        "difficulty": "normal",
        "gamemode": "survival",
        "pvp": True,
        "spawn-protection": 16,
        "enable-command-block": False,
    }

    if mode == "vm":
        base_settings.update({
            "server-ip": "0.0.0.0",
            "view-distance": 8,
            "simulation-distance": 6,
            "enable-rcon": False,
        })
    else:  # local
        base_settings.update({
            "server-ip": "",
            "view-distance": 10,
            "simulation-distance": 10,
            "enable-rcon": False,
        })

    return base_settings


def generate_server_properties(
    template_path: Path,
    output_path: Path,
    mode: str,
    mc_version: str
) -> None:
    """
    Generate server.properties from template.

    Args:
        template_path: Path to template file
        output_path: Path to output file
        mode: Deployment mode ("local" or "vm")
        mc_version: Minecraft version
    """
    settings = get_mode_specific_settings(mode)

    # Read template
    if template_path.exists():
        with open(template_path, 'r') as f:
            content = f.read()
    else:
        # Generate basic template if not exists
        content = "\n".join([f"{k}={v}" for k, v in settings.items()])

    # Write output
    with open(output_path, 'w') as f:
        f.write(content)

    console.print(f"[green]✓[/green] Generated server.properties for {mode} mode")


def validate_ram(ram: str) -> bool:
    """
    Validate RAM format (e.g., "4G", "2048M").

    Args:
        ram: RAM string

    Returns:
        True if valid format
    """
    import re
    pattern = r'^\d+[GM]$'
    return bool(re.match(pattern, ram.upper()))


def validate_mc_version(version: str) -> bool:
    """
    Validate Minecraft version format.

    Args:
        version: Version string (e.g., "1.21.1")

    Returns:
        True if valid format
    """
    import re
    pattern = r'^\d+\.\d+(\.\d+)?$'
    return bool(re.match(pattern, version))
