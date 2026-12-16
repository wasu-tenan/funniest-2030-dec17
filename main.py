"""Write one funny, realistic, wholesome prediction about 2030.

The line was chosen from the candidates in candidates.md. It puts a
named human (Mom), exact numbers (3, 2, 47), and a familiar object
(the family group chat) up front, then lands on a gentle surprise:
a cat nobody remembers adopting. AI assistants joining family chats
is an easy forecast to believe by 2030, and the cat keeps it warm.
"""

import os
from pathlib import Path


PREDICTION = (
    "In 2030, Mom's family group chat will hold 3 humans, "
    "2 AI assistants, and 47 photos of a cat nobody "
    "remembers adopting."
)

MAX_CHARACTERS = 160


def output_path() -> Path:
    """Return where the entry belongs, honouring MAKEFUN_OUTPUT_DIR."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = Path(configured) if configured else Path("/output")
    return directory / "entry.txt"


def main() -> None:
    if not 1 <= len(PREDICTION) <= MAX_CHARACTERS:
        raise ValueError("prediction must be between 1 and 160 characters")

    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(PREDICTION + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
