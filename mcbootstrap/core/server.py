"""Server installation and management"""
import subprocess
from pathlib import Path
from typing import Optional
from rich.console import Console
from rich.panel import Panel

from mcbootstrap.utils.download import download_file, fetch_json
from mcbootstrap.utils.system import make_executable, detect_terminal_multiplexer, get_os

console = Console()


def get_fabric_installer_url(mc_version: str) -> Optional[str]:
    """
    Get Fabric installer download URL for a Minecraft version.

    Args:
        mc_version: Minecraft version

    Returns:
        Installer URL or None if not found
    """
    # Fabric meta API
    api_url = f"https://meta.fabricmc.net/v2/versions/loader/{mc_version}"

    data = fetch_json(api_url)
    if not data or len(data) == 0:
        console.print(f"[red]✗[/red] No Fabric loader found for Minecraft {mc_version}")
        return None

    # Get latest loader version
    loader_version = data[0]["loader"]["version"]

    # Fabric installer URL
    installer_url = f"https://meta.fabricmc.net/v2/versions/loader/{mc_version}/{loader_version}/1.0.0/server/jar"

    return installer_url


def install_fabric_server(mc_version: str, install_dir: Path) -> bool:
    """
    Install Fabric server.

    Args:
        mc_version: Minecraft version
        install_dir: Directory to install server

    Returns:
        True if installation successful
    """
    console.print(f"\n[cyan]Installing Fabric server {mc_version}...[/cyan]")

    # Create install directory
    install_dir.mkdir(parents=True, exist_ok=True)

    # Get installer URL
    installer_url = get_fabric_installer_url(mc_version)
    if not installer_url:
        return False

    # Download server JAR
    server_jar = install_dir / "fabric-server-launch.jar"
    success = download_file(
        installer_url,
        server_jar,
        f"Downloading Fabric server {mc_version}"
    )

    if not success:
        return False

    console.print("[green]✓[/green] Fabric server installed successfully")
    return True


def accept_eula(install_dir: Path) -> None:
    """
    Accept Minecraft EULA.

    Args:
        install_dir: Server installation directory
    """
    eula_path = install_dir / "eula.txt"
    with open(eula_path, 'w') as f:
        f.write("eula=true\n")
    console.print("[green]✓[/green] Accepted Minecraft EULA")


def generate_server_properties(install_dir: Path, mode: str) -> None:
    """
    Generate server.properties file.

    Args:
        install_dir: Server installation directory
        mode: Deployment mode ("local" or "vm")
    """
    properties_path = install_dir / "server.properties"

    # Base properties
    properties = {
        "server-port": "25565",
        "max-players": "20",
        "difficulty": "normal",
        "gamemode": "survival",
        "pvp": "true",
        "spawn-protection": "16",
        "enable-command-block": "false",
        "motd": "A Minecraft Server powered by MCBootstrap",
    }

    # Mode-specific settings
    if mode == "vm":
        properties.update({
            "server-ip": "0.0.0.0",
            "view-distance": "8",
            "simulation-distance": "6",
        })
    else:  # local
        properties.update({
            "server-ip": "",
            "view-distance": "10",
            "simulation-distance": "10",
        })

    # Write properties file
    with open(properties_path, 'w') as f:
        for key, value in properties.items():
            f.write(f"{key}={value}\n")

    console.print(f"[green]✓[/green] Generated server.properties for {mode} mode")


def generate_start_script(install_dir: Path, ram: str, mode: str) -> Path:
    """
    Generate server start script.

    Args:
        install_dir: Server installation directory
        ram: RAM allocation (e.g., "4G")
        mode: Deployment mode ("local" or "vm")

    Returns:
        Path to generated script
    """
    script_path = install_dir / "start.sh"

    # Detect terminal multiplexer for VM mode
    multiplexer = None
    if mode == "vm":
        multiplexer = detect_terminal_multiplexer()

    # Generate script content
    if mode == "vm" and multiplexer == "screen":
        script_content = f"""#!/bin/bash
# MCBootstrap server start script (VM mode with screen)

cd "$(dirname "$0")"

if screen -list | grep -q "minecraft"; then
    echo "Server is already running in screen session 'minecraft'"
    echo "Attach with: screen -r minecraft"
    exit 1
fi

screen -dmS minecraft java -Xmx{ram} -Xms{ram} -jar fabric-server-launch.jar nogui

echo "Server started in screen session 'minecraft'"
echo "Attach with: screen -r minecraft"
echo "Detach with: Ctrl+A then D"
"""
    elif mode == "vm" and multiplexer == "tmux":
        script_content = f"""#!/bin/bash
# MCBootstrap server start script (VM mode with tmux)

cd "$(dirname "$0")"

if tmux has-session -t minecraft 2>/dev/null; then
    echo "Server is already running in tmux session 'minecraft'"
    echo "Attach with: tmux attach -t minecraft"
    exit 1
fi

tmux new-session -d -s minecraft "java -Xmx{ram} -Xms{ram} -jar fabric-server-launch.jar nogui"

echo "Server started in tmux session 'minecraft'"
echo "Attach with: tmux attach -t minecraft"
echo "Detach with: Ctrl+B then D"
"""
    else:
        # Local mode or VM without multiplexer
        script_content = f"""#!/bin/bash
# MCBootstrap server start script

cd "$(dirname "$0")"

java -Xmx{ram} -Xms{ram} -jar fabric-server-launch.jar nogui
"""

    # Write script
    with open(script_path, 'w') as f:
        f.write(script_content)

    # Make executable
    make_executable(script_path)

    console.print(f"[green]✓[/green] Generated start script: {script_path.name}")
    return script_path


def generate_stop_script(install_dir: Path, mode: str) -> Path:
    """
    Generate server stop script.

    Args:
        install_dir: Server installation directory
        mode: Deployment mode

    Returns:
        Path to generated script
    """
    script_path = install_dir / "stop.sh"

    multiplexer = None
    if mode == "vm":
        multiplexer = detect_terminal_multiplexer()

    if mode == "vm" and multiplexer == "screen":
        script_content = """#!/bin/bash
# Stop Minecraft server running in screen

screen -S minecraft -X stuff "stop$(printf \\r)"
echo "Sent stop command to server"
"""
    elif mode == "vm" and multiplexer == "tmux":
        script_content = """#!/bin/bash
# Stop Minecraft server running in tmux

tmux send-keys -t minecraft "stop" Enter
echo "Sent stop command to server"
"""
    else:
        script_content = """#!/bin/bash
# Stop Minecraft server

echo "Please stop the server from its console with the 'stop' command"
"""

    with open(script_path, 'w') as f:
        f.write(script_content)

    make_executable(script_path)

    console.print(f"[green]✓[/green] Generated stop script: {script_path.name}")
    return script_path


def print_next_steps(install_dir: Path, mode: str) -> None:
    """
    Print next steps for the user.

    Args:
        install_dir: Server installation directory
        mode: Deployment mode
    """
    multiplexer = detect_terminal_multiplexer() if mode == "vm" else None

    next_steps = f"""
[bold green]✓ Server setup complete![/bold green]

[bold]Next steps:[/bold]

1. Start the server:
   [cyan]cd {install_dir}[/cyan]
   [cyan]./start.sh[/cyan]

   Or use: [cyan]mcbootstrap start[/cyan]

2. Stop the server:
   [cyan]./stop.sh[/cyan]

   Or use: [cyan]mcbootstrap stop[/cyan]
"""

    if mode == "vm" and multiplexer:
        attach_cmd = "screen -r minecraft" if multiplexer == "screen" else "tmux attach -t minecraft"
        detach_key = "Ctrl+A then D" if multiplexer == "screen" else "Ctrl+B then D"

        next_steps += f"""
[bold]VM Mode:[/bold]
- Server runs in {multiplexer} session 'minecraft'
- Attach to console: [cyan]{attach_cmd}[/cyan]
- Detach from console: [cyan]{detach_key}[/cyan]
"""

    if mode == "vm":
        next_steps += """
[bold]Firewall:[/bold]
- Ensure port 25565 is open:
  [cyan]sudo ufw allow 25565/tcp[/cyan]  (Ubuntu/Debian)
  [cyan]sudo firewall-cmd --add-port=25565/tcp --permanent[/cyan]  (Fedora/RHEL)
"""

    console.print(Panel(next_steps, border_style="green"))
