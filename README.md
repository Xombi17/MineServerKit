# MCServerBootstrap

A reproducible Minecraft server bootstrap CLI tool that automates setup, configuration, and deployment. Clone the repo, run one command, and get a fully optimized Fabric server with performance mods.

## Features

- ⚡ One-command server setup
- 🔧 Fabric server support with automatic installation
- 📦 Auto-download performance mods from Modrinth
- 🧩 Interactive wizard for easy configuration
- 🛠️ Supports both local and VM/cloud deployments
- 🧪 Reproducible environments
- 🎯 Smart Java version detection and validation

## Quick Start

```bash
# Clone the repository
git clone https://github.com/your-username/MineServer.git
cd MineServer

# Create virtual environment and install
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -e .

# Run setup (interactive wizard)
mcbootstrap setup

# Or use CLI flags for quick setup
mcbootstrap setup --version 1.21.1 --ram 4G --mode local

# Start the server
mcbootstrap start
```

## Requirements

- Python 3.9+
- Java 17+ (for Minecraft 1.20+)
- Internet connection (for downloads)
- 500MB+ free disk space

## Installation

### From Source

```bash
git clone https://github.com/your-username/MineServer.git
cd MineServer
python -m venv venv
source venv/bin/activate
pip install -e .
```

## Usage

### Setup Server

**Interactive mode** (recommended for first-time users):
```bash
mcbootstrap setup
```

**Quick mode** (for advanced users):
```bash
mcbootstrap setup --version 1.21.1 --ram 4G --mode local
```

**Options:**
- `--version`: Minecraft version (e.g., 1.21.1)
- `--ram`: RAM allocation (e.g., 2G, 4G, 8G)
- `--mode`: Deployment mode (`local` or `vm`)
- `--no-mods`: Skip mod installation
- `--dry-run`: Show what would happen without executing

### Start Server

```bash
mcbootstrap start
```

Or manually:
```bash
cd server
./start.sh
```

### Stop Server

```bash
mcbootstrap stop
```

### Update Mods

```bash
mcbootstrap update-mods
```

## Deployment Modes

### Local Mode
- For desktop/laptop development
- Interactive server console
- Optimized for local play

### VM Mode
- For remote servers (AWS, VPS, etc.)
- Runs in screen/tmux session
- Headless configuration
- Optimized for remote access

## Performance Mods

By default, the following performance mods are installed:

- **lithium** - General-purpose optimization
- **ferritecore** - Memory optimization
- **modernfix** - Startup and runtime improvements
- **krypton** - Network stack optimization
- **c2me-fabric** - Chunk generation optimization (optional)
- **vmp-fabric** - Multi-threaded optimization
- **noisium** - World generation optimization (optional)
- **alternate-current** - Redstone optimization
- **servercore** - Server-specific optimizations
- **packet-fixer** - Network packet optimization (optional)

## Configuration

Configuration is stored in `config.json`:

```json
{
  "mode": "local",
  "mc_version": "1.21.1",
  "ram": "4G",
  "server_type": "fabric",
  "mods_enabled": true
}
```

## Project Structure

```
MineServer/
├── mcbootstrap/           # Main package
│   ├── cli.py            # CLI entry point
│   ├── core/             # Core functionality
│   │   ├── java.py       # Java detection
│   │   ├── config.py     # Configuration management
│   │   ├── server.py     # Server installation
│   │   └── mods.py       # Mod management
│   ├── wizard/           # Interactive wizard
│   └── utils/            # Utilities
├── configs/              # Configuration templates
│   ├── mod_profiles/     # Mod profiles
│   └── server.properties.template
├── server/               # Generated server files (after setup)
├── pyproject.toml        # Package configuration
└── README.md
```

## Development

### Setup Development Environment

```bash
git clone https://github.com/your-username/MineServer.git
cd MineServer
python -m venv venv
source venv/bin/activate
pip install -e .
pip install -r requirements-dev.txt
```

### Run Tests

```bash
pytest tests/
```

### Code Formatting

```bash
black mcbootstrap/
flake8 mcbootstrap/
```

## Troubleshooting

### Java Not Found

Install Java 17+:
- **Ubuntu/Debian**: `sudo apt install openjdk-17-jdk`
- **Fedora**: `sudo dnf install java-17-openjdk`
- **macOS**: `brew install openjdk@17`
- **Windows**: Download from [Adoptium](https://adoptium.net/)

### Port Already in Use

Change the port in `server/server.properties`:
```properties
server-port=25566
```

### Mods Not Downloading

- Check internet connection
- Verify Minecraft version is supported by mods
- Some mods may not be available for all versions

### VM Mode: Can't Connect

Ensure firewall allows port 25565:
```bash
# Ubuntu/Debian
sudo ufw allow 25565/tcp

# Fedora/RHEL
sudo firewall-cmd --add-port=25565/tcp --permanent
sudo firewall-cmd --reload
```

## Design Principles

- ❌ No large files in repo (worlds, mods, JARs)
- ✅ Everything downloaded from official sources
- ✅ Fully reproducible setup
- ✅ Config-driven architecture
- ✅ Idempotent operations

## Roadmap

- [ ] Support for Forge and Paper server types
- [ ] Multiple mod profiles (vanilla+, technical, etc.)
- [ ] CurseForge API integration
- [ ] Docker containerization
- [ ] Web dashboard for server management
- [ ] Automatic backups
- [ ] Multi-server management

## Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you would like to change.

## License

MIT License

## Acknowledgments

- [Fabric](https://fabricmc.net/) - Mod loader
- [Modrinth](https://modrinth.com/) - Mod distribution platform
- [Typer](https://typer.tiangolo.com/) - CLI framework
- [Rich](https://rich.readthedocs.io/) - Terminal formatting

---

**Built for developers, hackers, and server builders who value speed, automation, and clean systems.**
