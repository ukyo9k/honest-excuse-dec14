"""The Honest Excuse — writes one excuse line to /output/entry.txt."""

import os

LINE = (
    "Honestly, I kept saying I'd start after one quick email — four days "
    "later my inbox is spotless, my calendar is full of 'focus time,' and "
    "the report is still a blank doc with a confident title."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
