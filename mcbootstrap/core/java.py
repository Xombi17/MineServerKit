"""Java detection and validation"""
import subprocess
import re
from typing import Tuple, Optional


def detect_java() -> Tuple[bool, Optional[int]]:
    """
    Detect if Java is installed and return version.

    Returns:
        Tuple of (installed: bool, version: Optional[int])
    """
    try:
        result = subprocess.run(
            ["java", "-version"],
            capture_output=True,
            text=True,
            timeout=5
        )

        # Java outputs version to stderr
        output = result.stderr

        # Parse version number (e.g., "17.0.1" -> 17)
        match = re.search(r'version "(\d+)\.', output)
        if not match:
            match = re.search(r'version "(\d+)"', output)

        if match:
            major_version = int(match.group(1))
            return True, major_version

        return False, None

    except (subprocess.TimeoutExpired, FileNotFoundError, subprocess.SubprocessError):
        return False, None


def get_required_java_version(mc_version: str) -> int:
    """
    Get required Java version for a Minecraft version.

    Args:
        mc_version: Minecraft version (e.g., "1.21.1")

    Returns:
        Required Java major version
    """
    # Parse MC version
    parts = mc_version.split(".")
    if len(parts) < 2:
        return 17  # Default to Java 17

    major = int(parts[0])
    minor = int(parts[1])

    # MC version to Java version mapping
    if major == 1:
        if minor >= 20:
            return 17
        elif minor >= 18:
            return 17
        elif minor == 17:
            return 16
        else:
            return 8

    return 17  # Default for future versions


def validate_java(mc_version: str, java_version: Optional[int]) -> Tuple[bool, str]:
    """
    Validate if Java version is compatible with MC version.

    Args:
        mc_version: Minecraft version
        java_version: Detected Java version (None if not installed)

    Returns:
        Tuple of (valid: bool, error_message: str)
    """
    required = get_required_java_version(mc_version)

    if java_version is None:
        return False, (
            f"Java not detected. Minecraft {mc_version} requires Java {required}+.\n"
            f"Install from: https://adoptium.net/"
        )

    if java_version < required:
        return False, (
            f"Minecraft {mc_version} requires Java {required}+. You have Java {java_version}.\n"
            f"Upgrade from: https://adoptium.net/"
        )

    return True, ""


def get_java_install_instructions() -> str:
    """Get platform-specific Java installation instructions."""
    return """
Java Installation:

1. Download Java 17+ from: https://adoptium.net/
2. Or use package manager:
   - Ubuntu/Debian: sudo apt install openjdk-17-jdk
   - Fedora: sudo dnf install java-17-openjdk
   - macOS: brew install openjdk@17
   - Windows: Download from adoptium.net

3. Verify installation: java -version
"""
