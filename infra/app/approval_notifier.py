from telegram_notifier import send_message
import json
from pathlib import Path

APPROVAL_INBOX = Path("../inbox/approvals")

def notify_approval(request_path: Path):
    with open(request_path) as f:
        req = json.load(f)

    msg = (
        "🛂 *Approval Requested*\n\n"
        f"Agent: `{req['agent']}`\n"
        f"Summary: {req['summary']}\n"
        f"Scope: {req['scope']}\n"
        f"Risk: {req['risk']}\n\n"
        f"Reply:\n"
        f"`approve {req['request_id']}` or `reject {req['request_id']}`"
    )

    send_message(msg)
