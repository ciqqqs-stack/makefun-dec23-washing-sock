#!/usr/bin/env python3
"""The Funniest One-Line Excuse: Your Washing Machine Ate a Sock entry: writes entry.txt for the grader."""
import os
from pathlib import Path
ENTRY = "I'm your washing machine, and I ate that sock because after 3 years of jeans, loose coins and bra hooks, you still blamed me for the clanking. Rent's due."
def output_path() -> Path:
    directory = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"
def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    target = output_path()
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} / 160 characters)")
if __name__ == "__main__":
    main()
