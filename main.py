"""Print one excuse for wearing pajamas all day and write it to /output/entry.txt."""

import os

LINE = "My wife bet Mom $20 I'd get dressed by noon, our son added $20 at 3, so these pajamas are a $40 investment until bedtime."


def main() -> None:
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
