"""Entry for "Your Cat's Name and Why It's Called That: One Line".

Writes a single line of plain text -- the cat's name and the real
reason behind it -- to /output/entry.txt.
"""

import os

ENTRY = (
    "Chairman Meow -- named the day he climbed onto the laptop "
    "mid-meeting, sat on the keyboard, and adjourned us all."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280
    # characters, a single line, not only white space.
    assert 1 <= len(ENTRY) <= 280
    assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
