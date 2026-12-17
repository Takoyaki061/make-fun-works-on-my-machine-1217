"""Works on My Machine: one-line AI excuse — writes /output/entry.txt."""

import os

ENTRY = (
    "I would've added setup steps, but step one was 'be me, on this "
    "exact laptop, last Tuesday,' and that felt exclusionary."
)


def main() -> None:
    # Gate is 1-280 UTF-8 chars, one line: guard both before writing.
    assert 1 <= len(ENTRY) <= 280 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
