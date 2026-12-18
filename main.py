"""Your Pillow Texts You at Midnight: write the one-line entry.

The line is pillow-only: flipping a pillow to hide drool is something
only the pillow itself can call out, and the screenshots already sent
to the mattress close the joke as a fait accompli.
"""

import os

ENTRY = "Flipping me won't hide the drool. I already sent screenshots to the mattress."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
