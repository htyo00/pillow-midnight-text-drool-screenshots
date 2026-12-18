"""Your Pillow Texts You at Midnight: write the one-line entry."""

import os

ENTRY = "Flipping me won't hide the drool. I already sent screenshots to the mattress."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
