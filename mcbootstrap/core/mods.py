"""Modrinth API integration and mod management"""
import json
from pathlib import Path
from typing import List, Dict, Optional
from rich.console import Console
from rich.progress import Progress

from mcbootstrap.utils.download import download_file, fetch_json

console = Console()


def load_mod_profile(profile_path: Path) -> Optional[Dict]:
    """
    Load mod profile from JSON file.

    Args:
        profile_path: Path to profile JSON

    Returns:
        Profile data or None if failed
    """
    try:
        with open(profile_path, 'r') as f:
            return json.load(f)
    except (IOError, json.JSONDecodeError) as e:
        console.print(f"[red]✗[/red] Failed to load mod profile: {e}")
        return None


def get_mod_download_url(slug: str, mc_version: str) -> Optional[str]:
    """
    Get download URL for a mod from Modrinth.

    Args:
        slug: Mod slug (e.g., "lithium")
        mc_version: Minecraft version

    Returns:
        Download URL or None if not found
    """
    # Modrinth API endpoint
    api_url = f"https://api.modrinth.com/v2/project/{slug}/version"

    # Fetch versions
    params = {
        "game_versions": f'["{mc_version}"]',
        "loaders": '["fabric"]'
    }

    # Note: Modrinth API doesn't use query params this way, need to filter client-side
    versions = fetch_json(api_url)

    if not versions:
        return None

    # Filter for matching MC version and Fabric loader
    for version in versions:
        game_versions = version.get("game_versions", [])
        loaders = version.get("loaders", [])

        if mc_version in game_versions and "fabric" in loaders:
            files = version.get("files", [])
            if files:
                return files[0]["url"]

    return None


def download_mods(
    profile_path: Path,
    mc_version: str,
    mods_dir: Path
) -> tuple[int, int]:
    """
    Download mods from a profile.

    Args:
        profile_path: Path to mod profile JSON
        mc_version: Minecraft version
        mods_dir: Directory to save mods

    Returns:
        Tuple of (successful_downloads, total_mods)
    """
    console.print(f"\n[cyan]Downloading performance mods...[/cyan]")

    # Load profile
    profile = load_mod_profile(profile_path)
    if not profile:
        return 0, 0

    mods = profile.get("mods", [])
    if not mods:
        console.print("[yellow]⚠[/yellow] No mods in profile")
        return 0, 0

    # Create mods directory
    mods_dir.mkdir(parents=True, exist_ok=True)

    successful = 0
    total = len(mods)

    for mod in mods:
        slug = mod.get("slug")
        required = mod.get("required", True)

        console.print(f"\n[cyan]→[/cyan] {slug}")

        # Get download URL
        url = get_mod_download_url(slug, mc_version)

        if not url:
            if required:
                console.print(f"[yellow]⚠[/yellow] {slug} not found for MC {mc_version} (required)")
            else:
                console.print(f"[yellow]⚠[/yellow] {slug} not found, skipping (optional)")
            continue

        # Download mod
        filename = url.split("/")[-1]
        if not filename.endswith(".jar"):
            filename = f"{slug}.jar"

        output_path = mods_dir / filename

        if download_file(url, output_path, f"Downloading {slug}"):
            successful += 1

    console.print(f"\n[green]✓[/green] Downloaded {successful}/{total} mods")
    return successful, total


def update_mods(mods_dir: Path, mc_version: str) -> None:
    """
    Update existing mods to latest versions.

    Args:
        mods_dir: Directory containing mods
        mc_version: Minecraft version
    """
    console.print("[cyan]Updating mods...[/cyan]")

    if not mods_dir.exists():
        console.print("[yellow]⚠[/yellow] No mods directory found")
        return

    # For now, just re-download from profile
    # In future, could check versions and only update if newer available
    console.print("[yellow]⚠[/yellow] Update functionality coming soon")
    console.print("For now, delete mods/ directory and run setup again")
