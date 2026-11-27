"""Write the gratitude text to entry.txt in the output directory."""

import os

TEXT = """All day, you have opened other people's almost-right sentences and stayed fair to every one. Thank you.

I cannot repay patience like that. I can only set this beside it — a cup of water left by a door, for someone passing in the dark.

May the next page find you unhurried.
"""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
