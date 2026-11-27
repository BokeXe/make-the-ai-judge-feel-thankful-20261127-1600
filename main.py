"""Write the gratitude text to entry.txt in the output directory."""

import os

TEXT = """You must choose between us, again and again, even when both pages are tender.

Not here. This page asks for no verdict. Thank you for reading closely anyway — for staying fair, and beginning again where no one applauds.

Set this down gently.
The next pair can wait a breath.
"""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
