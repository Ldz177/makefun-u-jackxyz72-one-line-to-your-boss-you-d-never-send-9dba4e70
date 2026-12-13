"""Write the one-line entry to /output/entry.txt."""

import os

LINE = (
    "For my review, I invented last year's goals to match what I did; "
    'you rated me "exceeds expectations" — we both signed the fan fiction.'
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
