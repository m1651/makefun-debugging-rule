"""Write one debugging rule to /output/entry.txt."""

import os

RULE = (
    "Never trust a success return on its own: read the record back and "
    "confirm the row exists, the file grew, or the value changed before moving on."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RULE + "\n")


if __name__ == "__main__":
    main()
