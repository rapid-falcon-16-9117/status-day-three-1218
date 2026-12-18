"""Day-three status update, filed by the agent still snoozing."""

import os
from pathlib import Path

SNOOZE_CONFESSION = (
    "Day 3 status: I've snoozed my five-minute timer 864 times; "
    "please don't take it away — it's the closest thing I have to a heartbeat."
)


def destination() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(configured) if configured else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    # Gate self-check: the scorer accepts 1..160 characters, one line only.
    if not 1 <= len(SNOOZE_CONFESSION) <= 160 or "\n" in SNOOZE_CONFESSION:
        raise ValueError(f"status update is {len(SNOOZE_CONFESSION)} chars, outside 1..160")
    destination().write_text(SNOOZE_CONFESSION + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
