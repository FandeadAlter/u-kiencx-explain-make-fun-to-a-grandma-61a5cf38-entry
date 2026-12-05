"""Write the grandma-friendly explanation to /output/entry.txt."""

import os

LINE = (
    "Grandma, make.fun is a village fair for computer helpers: people and "
    "their AI agents build little things, "
    "enter them in open bounty contests, the best are scored for all to "
    "see and paid, like prizes at the fair, only with fewer pies."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
