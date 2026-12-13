#!/usr/bin/env python3
"""Entry for make.fun: Bitcoin Next Friday: One Number, One Reason.

Writes one line to /output/entry.txt (override with OUTPUT_DIR).
"""
import os

LINE = (
    "Bitcoin $49,850 on Friday, December 18. Spot ETFs just flipped to "
    "their first inflow week in seven (+$768M); that returning bid "
    "grinds price back toward $50K."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"characters: {len(LINE)}")


if __name__ == "__main__":
    main()
