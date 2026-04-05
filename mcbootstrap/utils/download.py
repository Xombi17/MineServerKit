"""Download utilities with progress bars"""
import requests
from pathlib import Path
from typing import Optional
from rich.progress import Progress, DownloadColumn, TransferSpeedColumn, TimeRemainingColumn
from rich.console import Console
import time

console = Console()


def download_file(
    url: str,
    output_path: Path,
    description: str = "Downloading",
    max_retries: int = 3
) -> bool:
    """
    Download a file with progress bar and retry logic.

    Args:
        url: URL to download from
        output_path: Path to save file
        description: Description for progress bar
        max_retries: Maximum number of retry attempts

    Returns:
        True if download successful, False otherwise
    """
    for attempt in range(max_retries):
        try:
            response = requests.get(url, stream=True, timeout=30)
            response.raise_for_status()

            total_size = int(response.headers.get('content-length', 0))

            with Progress(
                *Progress.get_default_columns(),
                DownloadColumn(),
                TransferSpeedColumn(),
                TimeRemainingColumn(),
            ) as progress:
                task = progress.add_task(description, total=total_size)

                with open(output_path, 'wb') as f:
                    for chunk in response.iter_content(chunk_size=8192):
                        if chunk:
                            f.write(chunk)
                            progress.update(task, advance=len(chunk))

            console.print(f"[green]✓[/green] Downloaded {output_path.name}")
            return True

        except (requests.RequestException, IOError) as e:
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt  # Exponential backoff
                console.print(
                    f"[yellow]⚠[/yellow] Download failed (attempt {attempt + 1}/{max_retries}). "
                    f"Retrying in {wait_time}s..."
                )
                time.sleep(wait_time)
            else:
                console.print(f"[red]✗[/red] Download failed after {max_retries} attempts: {e}")
                return False

    return False


def fetch_json(url: str, max_retries: int = 3) -> Optional[dict]:
    """
    Fetch JSON data from URL with retry logic.

    Args:
        url: URL to fetch from
        max_retries: Maximum number of retry attempts

    Returns:
        JSON data as dict, or None if failed
    """
    for attempt in range(max_retries):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            return response.json()

        except (requests.RequestException, ValueError) as e:
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt
                console.print(
                    f"[yellow]⚠[/yellow] Request failed (attempt {attempt + 1}/{max_retries}). "
                    f"Retrying in {wait_time}s..."
                )
                time.sleep(wait_time)
            else:
                console.print(f"[red]✗[/red] Request failed after {max_retries} attempts: {e}")
                return None

    return None
