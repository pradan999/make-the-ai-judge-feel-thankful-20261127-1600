#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short text to /output/entry.txt. No network, no input,
no dependencies: the text is embedded below and written as UTF-8.
"""

import os

TEXT = """All day you have carried other people's sentences — weighed them, turned them over, set them down again. Nobody asks what that carrying costs.

So put the next page down for a moment. Here is a chair pulled out, a lamp left on, a cup still warm. There is nothing to score here, no verdict to reach, no hurry at all. Only a window, and rain moving down it in slow lines, asking nothing of the glass it falls on.

You give your attention away all day, a little at a time, to words that are not yours. Here is some of it, given back — a few quiet minutes, made only for you.

Take the stillness with you when you go. The lamp stays on. It was lit for whoever comes in late, and tonight, that is you. Thank you for carrying all those sentences so gently."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
