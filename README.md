# MineServerKit
A reproducible Minecraft server bootstrap toolkit that automates setup, configuration, and deployment. Clone the repo, choose your server type, version, and mods, and run a single script to spin up a fully optimized server. Designed for local, VPS, and cloud environments with zero manual downloads.


# 🚀 MCServerBootstrap

> A reproducible, one-command Minecraft server setup toolkit.

MCServerBootstrap is a CLI-first infrastructure tool that allows you to quickly spin up fully configured Minecraft servers across local machines, VPS, or cloud environments.

---

## 🧠 Overview

Setting up a Minecraft server is often repetitive and error-prone. This project automates:

* Server installation (Fabric / Forge / Paper)
* Java setup and compatibility
* Mod/plugin installation from official sources
* Performance optimization
* Environment configuration

All with a **single command workflow**.

---

## 🎯 Features

* ⚡ One-command server setup
* 🔧 Supports multiple server types (Fabric, Forge, Paper)
* 📦 Auto-download mods/plugins (Modrinth API)
* 🧩 Predefined mod profiles (Performance, Vanilla+, etc.)
* 🛠️ Auto-generated configs (`server.properties`, EULA)
* 🧪 Reproducible environments (local, VPS, cloud)
* 🐳 Optional Docker support

---

## 📁 Project Structure

```
minecraft-server-bootstrap/
│
├── scripts/
│   ├── setup.sh
│   ├── install_server.sh
│   ├── install_mods.sh
│   ├── update_mods.sh
│   └── start.sh
│
├── configs/
│   ├── server.properties.template
│   ├── performance_mods.json
│   └── mod_profiles/
│
├── versions/
│   └── supported_versions.json
│
├── ui/
│   ├── cli.py
│
├── Dockerfile
├── .env.example
├── README.md
└── .gitignore
```

---

## ⚙️ Getting Started

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/MCServerBootstrap.git
cd MCServerBootstrap
```

---

### 2️⃣ Configure Environment

Create a `.env` file from the example:

```bash
cp .env.example .env
```

Edit `.env`:

```env
SERVER_TYPE=FABRIC
MC_VERSION=1.20.1
USE_MODS=true
MOD_PROFILE=PERFORMANCE
RAM=4G
PORT=25565
```

---

### 3️⃣ Run Setup

```bash
chmod +x scripts/setup.sh
./scripts/setup.sh
```

---

### 4️⃣ Start Server

```bash
./scripts/start.sh
```

---

## 🧩 Supported Server Types

* Fabric
* Forge
* Paper / Spigot

---

## ⚡ Performance Mod Stack (Default)

Automatically installs (Fabric profile):

lithium
ferritecore
modernfix
krypton
c2me
vmp
noisium
alternate-current
servercore
packetfixer

---

## 🛠️ CLI Wizard (Optional)

Run interactive setup:

```bash
python ui/cli.py
```

This will:

* Ask configuration questions
* Generate `.env`
* Trigger setup

---

## 🐳 Docker Support

Build and run using Docker:

```bash
docker build -t mc-server .
docker run -p 25565:25565 mc-server
```

---

## 🔐 Design Principles

* ❌ No large files in repo (worlds, mods)
* ✅ Everything downloaded from official sources
* ✅ Fully reproducible setup
* ✅ Config-driven architecture

---

## ⚠️ Notes

* Client-side mods like Xaero’s Minimap are NOT synced via server
* Chunk preloading tools improve performance but not map visibility

---

## 🚀 Future Roadmap

* Web-based UI dashboard
* AWS / cloud deployment scripts
* Auto backup system (S3/GDrive)
* Multi-server management

---

## 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.

---

## 📄 License

MIT License

---

## 💡 Vision

To make Minecraft server setup as simple as:

```bash
git clone && ./setup.sh
```

---

**Built for developers, hackers, and server builders who value speed, automation, and clean system
