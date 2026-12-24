"""Write the single mug text for the 3 PM refill bounty."""

from pathlib import Path
import os

OPENING = "3 PM. Empty since noon"
TURN = " and your water bottle just matched with me."
PUNCH = " Refill me before I swipe right."
TEXT = OPENING + TURN + PUNCH


def write_entry() -> Path:
    if not 1 <= len(TEXT) <= 160:
        raise ValueError("entry text must be 1-160 characters")
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(TEXT + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
