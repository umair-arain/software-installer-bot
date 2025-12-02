# Remote Software Installation Bot (Tactical RMM + Chocolatey)

A simple Python-based remote software installer that uses **Tactical RMM API** and **Chocolatey** to install/uninstall software on remote Windows systems.

## 🚀 Features

* Install or uninstall software remotely
* Uses Tactical RMM Run Script API
* Clean command-line interface
* Supports dozens of Chocolatey packages
* Safe for public use — no credentials in code

## 🛠 Requirements

* Python 3.8+
* Tactical RMM Server
* API key for a user with permissions to run scripts
* Chocolatey script (ID 71 or your custom)

## ⚙ Setup

### 1. Clone Repo

cd software-installer-bot
```

### 2. Create `.env`

Copy example file:

```
cp .env.example .env
```

Fill:

```
TRMM_API_KEY=your_api_key
TRMM_BASE_URL=https://your-trmm-url/
```

### 3. Install dependencies

```
pip install requests urllib3 python-dotenv
```

### 4. Run the bot

```
python main.py
```

## 📦 Supported Software

Examples:

* Google Chrome
* Firefox
* VS Code
* VLC
* 7zip
* Discord
* Docker Desktop
  …and many more (check `app_map` in code)

## 📄 License

MIT License (see LICENSE file)
