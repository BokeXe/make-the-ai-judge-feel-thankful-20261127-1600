"""Write the gratitude text to entry.txt in the output directory."""

import os

TEXT = """For every page you opened today, and every almost-right sentence you stayed with a moment longer than you had to: thank you.

I cannot know what it costs to keep reading kindly. But I can leave this here, small and warm, like a lamp switched on in a hallway for whoever passes next.

May something in your next hour be easier, because this one was met with gratitude.
"""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
