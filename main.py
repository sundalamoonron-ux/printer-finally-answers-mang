#!/usr/bin/env python3
"""The Printer Finally Answers — writes one comeback line to /output/entry.txt.

The office printer finally talks back: weary, literal, faintly
passive-aggressive, keeping an exact count of every sheet it has ever
fed — and pointing out that the jam is always in tray 2. The joke lands
in one read: the machine did its job 12,437 times, the human thumps it
like a vending machine, and the punchline names the tray.
"""

import os

LINE = (
    "I have printed 12,437 pages without complaint. You thump me like a "
    "vending machine and blame me for your crooked paper. Tray 2. It is "
    "always tray 2."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 240, "entry must be 1-240 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE, "entry must be exactly one line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
