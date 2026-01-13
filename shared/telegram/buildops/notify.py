import requests
import json
from pathlib import Path

CONFIG = Path("/home/felix/HANGAR/shared/telegram/buildops/config.json")

def send(message: str):
    cfg = json.loads(CONFIG.read_text())

    url = f"https://api.telegram.org/bot{cfg['bot_token']}/sendMessage"
    payload = {
        "chat_id": cfg["chat_id"],
        "text": f"🛠️ BUILD OPS\n{message}"
    }

    requests.post(url, json=payload, timeout=10)
