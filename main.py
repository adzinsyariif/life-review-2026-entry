#!/usr/bin/env python3
"""Write a one-line review of my own life in 2026 to /output/entry.txt."""

from pathlib import Path

LINE = "★★☆☆☆ — 2026's big plot twist: I paid rent on time, then kept refreshing my bank app like it might applaud."
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert LINE.strip() == LINE
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
