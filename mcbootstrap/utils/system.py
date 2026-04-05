"""System utilities for OS detection and file operations"""
import platform
import shutil
import subprocess
from pathlib import Path
from typing import Optional
from rich.console import Console

console = Console()


def get_os() -> str:
    """
    Get operating system name.

    Returns:
        "linux", "darwin" (macOS), or "windows"
    """
    return platform.system().lower()


def check_command_exists(command: str) -> bool:
    """
    Check if a command exists in PATH.

    Args:
        command: Command name to check

    Returns:
        True if command exists
    """
    return shutil.which(command) is not None


def detect_terminal_multiplexer() -> Optional[str]:
    """
    Detect available terminal multiplexer.

    Returns:
        "screen", "tmux", or None
    """
    if check_command_exists("screen"):
        return "screen"
    elif check_command_exists("tmux"):
        return "tmux"
    return None


def make_executable(file_path: Path) -> None:
    """
    Make a file executable (Unix-like systems).

    Args:
        file_path: Path to file
    """
    if get_os() != "windows":
        file_path.chmod(0o755)
        console.print(f"[green]✓[/green] Made {file_path.name} executable")


def check_disk_space(path: Path, required_mb: int = 500) -> bool:
    """
    Check if sufficient disk space is available.

    Args:
        path: Path to check
        required_mb: Required space in MB

    Returns:
        True if sufficient space available
    """
    try:
        stat = shutil.disk_usage(path)
        available_mb = stat.free / (1024 * 1024)
        return available_mb >= required_mb
    except Exception:
        return True  # Assume OK if check fails


def run_command(command: list, cwd: Optional[Path] = None) -> tuple[bool, str]:
    """
    Run a shell command and return result.

    Args:
        command: Command as list of strings
        cwd: Working directory

    Returns:
        Tuple of (success: bool, output: str)
    """
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            cwd=cwd,
            timeout=300
        )
        return result.returncode == 0, result.stdout + result.stderr
    except (subprocess.TimeoutExpired, subprocess.SubprocessError) as e:
        return False, str(e)
