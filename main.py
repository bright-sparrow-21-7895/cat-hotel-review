"""Cat hotel review entry for make.fun.

Writes a one-line review in a cat's voice, rating its
human the way a guest would rate a hotel stay.
It scores the bed, the staff and the disappointing room service.
Output goes to /output/entry.txt with no trailing newline.
"""

import os

ENTRY = "2 stars: bed was my human's face (warm, wriggled), staff cracked the chin-scratch password, but room service plated kibble like I wouldn't notice."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
