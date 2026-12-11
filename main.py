"""Write the competition's one-line recipe to the output folder.

Three ingredients — salmon, miso, butter — and the one trick that makes
them taste expensive: brown the miso butter, sear the salmon in it, and
keep basting until the fish turns lacquered and glossy.
"""

import os
from pathlib import Path

FIRST = "Salmon, miso, butter"
METHOD = "sear salmon in browned miso butter, baste till lacquered"
RESULT = "finish with the pan juices — rich, glossy, restaurant salmon."

LINE = f"{FIRST}: {METHOD}, {RESULT}"


def pick_folder():
    """Take the harness folder when set, else the plain fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"


def emit(folder):
    """Create the folder if needed and write the recipe line into it."""
    destination = Path(folder) / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE, encoding="utf-8")


def main():
    emit(pick_folder())


if __name__ == "__main__":
    main()
