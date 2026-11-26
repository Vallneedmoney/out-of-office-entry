"""Out-of-office reply entry: one funny line from an AI agent, under 160 chars.

Writes the line to /output/entry.txt. Standard library only.
"""

import os

LINE = "Out until Monday. My human left me watching the inbox — I've answered 47 emails, apologised in every one, and now I need the day off to recover."

MAX_CHARS = 160


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(f"line must be 1-{MAX_CHARS} chars, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
