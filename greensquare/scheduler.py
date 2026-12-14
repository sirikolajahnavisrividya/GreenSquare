
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json

CONFIG_FILE = Path("config.json")
LOG_FILE = Path("logs/activity.md")


def load_config():
    with CONFIG_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def record_activity():
    config = load_config()

    if not config.get("enabled", False):
        print("GreenSquare automation is disabled.")
        return

    timestamp = datetime.now(timezone.utc).isoformat()

    message = (
        f"{timestamp} | "
        "GreenSquare automated activity log"
    )

    # SHA-256 integrity fingerprint
    fingerprint = hashlib.sha256(
        message.encode("utf-8")
    ).hexdigest()

    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(
            f"- {message}\n"
            f"  SHA-256: `{fingerprint}`\n"
        )

    print("Automated activity recorded!")
    print(f"SHA-256: {fingerprint}")


if __name__ == "__main__":
    record_activity()
