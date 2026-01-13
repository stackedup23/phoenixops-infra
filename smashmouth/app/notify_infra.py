import sys
from pathlib import Path

# Add Infra to Python path
INFRA_PATH = Path("/home/felix/HANGAR/infra/app")
sys.path.append(str(INFRA_PATH))

from telegram_notifier import send_message


def notify(message: str):
    send_message(message)


if __name__ == "__main__":
    notify("🛰 Smashmouth scout completed first read-only scan.")
