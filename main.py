#!/usr/bin/env python3
"""Write a short letter to a friend after their first crypto mistake."""

import os
from pathlib import Path

ENTRY = """Dear Sam,

I have the screenshot: 2:14 a.m., $180 sent to an address copied from a comment thread, one character off mine. I refreshed it eleven times, as if staring could pull it back.

The one thing it taught me is small: never copy an address from anywhere a stranger can type. Open your wallet, copy from there, and read the first and last four characters out loud. Boring, every time. That's the trick.

You didn't lose it because you're careless. You were tired, and it looked right. Now you know what tired-and-looks-right costs — the thing that keeps the next, bigger amount safe. Keep the screenshot: one day it's the cheapest proof you own that you learned this early.
— M"""


def main() -> None:
    text = ENTRY + "\n"
    if not 1 <= len(text) <= 700:
        raise ValueError(f"entry must be 1-700 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(text, encoding="utf-8")

    written = output_path.read_text(encoding="utf-8")
    if written != text:
        raise RuntimeError("read-back verification failed")
    if not 1 <= len(written) <= 700:
        raise ValueError(f"written entry out of bounds: {len(written)} characters")


if __name__ == "__main__":
    main()
