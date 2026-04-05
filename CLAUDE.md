# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## AI Agent Workflow Rules

**CRITICAL: All AI agents (Claude, Gemini, etc.) MUST follow this workflow:**

1. **Before making ANY changes:**
   - Read CLAUDE.md completely
   - Understand current architecture, commands, and conventions
   - Check if your changes affect documented behavior

2. **After making changes:**
   - Update CLAUDE.md if you modified:
     - Project structure (new directories/files)
     - CLI commands or their behavior
     - Configuration format or options
     - Development workflow
     - Tech stack or dependencies
   - Keep documentation in sync with code

3. **When in doubt:**
   - Read CLAUDE.md first
   - Update CLAUDE.md after
   - This file is the source of truth for project context

## Project Overview

MCServerBootstrap is a Python-based CLI tool that automates Minecraft Fabric server setup with performance mods. Supports both local development and remote VM/cloud deployments with a single command workflow.

**Current Status**: Active development - implementing core functionality

**Scope (v1.0):**
- Fabric server only
- Modrinth API for mods
- Performance mods by default
- Local and VM deployment modes

## Architecture

### Project Structure

```
mcserverbootstrap/
├── mcbootstrap/
│   ├── __init__.py
│   ├── cli.py              # Typer CLI entry point
│   ├── core/
│   │   ├── __init__.py
│   │   ├── server.py       # Server installation logic
│   │   ├── mods.py         # Modrinth API integration
│   │   ├── config.py       # Config parsing and validation
│   │   └── java.py         # Java detection and validation
│   ├── wizard/
│   │   ├── __init__.py
│   │   └── interactive.py  # Interactive setup wizard
│   └── utils/
│       ├── __init__.py
│       ├── download.py     # Download utilities with progress
│       └── system.py       # OS detection, file operations
├── configs/
│   ├── mod_profiles/
│   │   └── performance.json
│   └── server.properties.template
├── tests/
│   ├── test_server.py
│   ├── test_mods.py
│   ├── test_config.py
│   └── test_java.py
├── pyproject.toml          # Modern Python packaging
├── requirements.txt
├── CLAUDE.md
├── README.md
└── .gitignore
```

### Tech Stack

- **Language:** Python 3.9+
- **CLI Framework:** Typer (modern, excellent UX)
- **HTTP Client:** Requests (Modrinth API)
- **Config:** JSON (structured, type-safe)
- **Terminal UI:** Rich (progress bars, formatting)
- **Server Startup:** Dynamically generated bash scripts

## CLI Commands

```bash
# Setup server (interactive wizard if no flags)
mcbootstrap setup [--version MC_VERSION] [--ram RAM] [--mode local|vm]

# Start server
mcbootstrap start

# Stop server
mcbootstrap stop

# Update mods
mcbootstrap update-mods

# Dry run (show what would happen)
mcbootstrap setup --dry-run

# Skip mods installation
mcbootstrap setup --no-mods
```

## Configuration

Configuration stored in `config.json` (not .env):

```json
{
  "mode": "vm",
  "mc_version": "1.21.1",
  "ram": "8G",
  "server_type": "fabric",
  "mods_enabled": true
}
```

### Mode-Specific Settings

| Setting | Local Mode | VM Mode |
|---------|------------|---------|
| `gui` | `true` | `false` |
| `view-distance` | `10` | `8` |
| `simulation-distance` | `10` | `6` |
| `server-ip` | `` (localhost) | `0.0.0.0` |
| Startup | Interactive | Background (screen/tmux) |

## Development Workflow

### Initial Setup

```bash
git clone <repo>
cd mcserverbootstrap
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -e .
```

### Running Tests

```bash
pytest tests/
pytest tests/test_mods.py -v
```

### Running CLI (Development)

```bash
python -m mcbootstrap.cli setup
mcbootstrap setup  # after pip install -e .
```

## Key Design Principles

1. **Idempotency**: Running setup twice is safe - prompts before overwriting
2. **Reproducibility**: Same inputs = same outputs
3. **No binaries in repo**: All downloads from official sources
4. **Graceful degradation**: Optional mods can fail without breaking setup
5. **Clear errors**: Actionable error messages with solutions

## Implementation Notes

### Java Version Requirements
- MC 1.20+: Java 17+
- MC 1.18-1.19: Java 17+
- MC 1.17: Java 16+

### Modrinth API
- Cache responses locally to avoid rate limits
- Retry with exponential backoff on failures
- Skip optional mods if unavailable

### Start Script Generation
- Dynamically generated based on mode and config
- Detects screen/tmux availability
- Fallback to background process if neither available

### Error Handling
- **Critical errors** (exit): Java missing, Fabric download fails
- **Recoverable errors** (warn): Individual mod download fails
- **User errors** (re-prompt): Invalid input format

## Performance Mod Profile

Default mods installed (Fabric):
- lithium (required)
- ferritecore (required)
- modernfix (required)
- krypton (required)
- c2me-fabric (optional)
- vmp-fabric (required)
- noisium (optional)
- alternate-current (required)
- servercore (required)
- packet-fixer (optional)

## Future Enhancements (Out of Scope for v1)

- Forge and Paper server types
- Multiple mod profiles
- CurseForge API integration
- Docker containerization
- Web dashboard
- Automatic backups
