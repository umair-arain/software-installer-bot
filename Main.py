import os
import requests
import urllib3

# === CONFIGURATION (Loaded from Environment Variables) ===

API_KEY = os.getenv("TRMM_API_KEY", "")
BASE_URL = os.getenv("TRMM_BASE_URL", "")
SCRIPT_ID_INSTALL =   # Chocolatey script ID

headers = {
"X-API-KEY": API_KEY,
"Content-Type": "application/json"
}

# === Chocolatey Packages Map ===

app_map = {
"chrome": "googlechrome", "firefox": "firefox", "edge": "microsoft-edge", "brave": "brave", "opera": "opera",
"adobe reader": "adobereader", "foxit": "foxitreader", "libreoffice": "libreoffice-fresh", "openoffice": "openoffice",
"notepad++": "notepadplusplus", "vs code": "vscode", "atom": "atom",
"vlc": "vlc", "audacity": "audacity", "ffmpeg": "ffmpeg",
"7zip": "7zip", "zoom": "zoom", "teams": "microsoft-teams", "slack": "slack", "skype": "skype", "discord": "discord",
"git": "git", "nodejs": "nodejs", "python": "python3", "rust": "rust", "java": "jdk8", "maven": "maven",
"aws cli": "awscli", "azure cli": "azure-cli", "docker": "docker-desktop", "terraform": "terraform",
"mysql workbench": "mysql.workbench", "postgresql": "postgresql", "sqlite": "sqlite", "mongodb": "mongo", "dbeaver": "dbeaver",
"keepass": "keepass", "malwarebytes": "malwarebytes", "openssl": "openssl",
"sysinternals": "sysinternals", "powershell core": "powershell-core", "anydesk": "anydesk", "teamviewer": "teamviewer",
"spotify": "spotify", "steam": "steam", "minecraft": "minecraft"
}

def speak(text):
"""Simple print function used instead of TTS."""
print(text)

def confirm(prompt):
reply = input(f"{prompt} (yes/no): ").strip().lower()
return any(word in reply for word in ["yes", "y"])

def get_agent_by_hostname(hostname):
try:
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
agents = requests.get(BASE_URL + "agents/", headers=headers, verify=False).json()
return next((a for a in agents if a.get("hostname", "").lower() == hostname.lower()), None)
except Exception as e:
speak(f"Error finding hostname: {e}")
return None

def trigger_choco(agent_id, hostname, choco_package_name, command, mode):
args = ["-Mode", mode, "-PackageName", choco_package_name]
payload = {
"output": "nowait",
"emails": [],
"emailMode": "default",
"script": SCRIPT_ID_INSTALL,
"args": args,
"env_vars": [],
"run_as_user": False,
"timeout": 600
}

```
try:
    response = requests.post(
        BASE_URL + f"agents/{agent_id}/runscript/",
        headers=headers, json=payload, verify=False
    )
    if response.status_code == 200:
        speak(f"{mode.capitalize()} command for {command} sent to {hostname}.")
    else:
        speak(f"Failed with code {response.status_code}.")
except Exception as e:
    speak(f"Script trigger failed: {e}")
```

def main():
speak("Welcome to the remote software installer (text-based).")

```
# Hostname selection
while True:
    hostname_input = input("Enter the hostname of the system: ").strip().lower()
    if not hostname_input:
        continue
    if confirm(f"You entered '{hostname_input}'. Is that correct?"):
        break

agent = get_agent_by_hostname(hostname_input)
if not agent:
    speak("❌ No device found with that hostname.")
    return

hostname = agent.get("hostname", "Unknown")
agent_id = agent.get("agent_id")
speak(f"✅ Found: {hostname}. Ready to manage software.")

# Software operations
while True:
    command = input("Enter software to install/uninstall (or 'exit' to quit): ").strip().lower()
    if "exit" in command:
        speak("Goodbye!")
        break

    if command in app_map:
        choco_package_name = app_map[command]
        action_mode = input("Type 'install' or 'uninstall': ").strip().lower()

        if action_mode in ["install", "uninstall"]:
            if confirm(f"{action_mode.capitalize()} {command} on {hostname}?"):
                trigger_choco(agent_id, hostname, choco_package_name, command, action_mode)
            else:
                speak("❌ Cancelled.")
        else:
            speak("❌ Invalid mode. Type 'install' or 'uninstall'.")
    else:
        speak("❌ Unsupported software. Try another name.")
```

if **name** == "**main**":
try:
main()
except KeyboardInterrupt:
speak("Session ended.")
except Exception as e:
speak(f"Unexpected error: {e}")
