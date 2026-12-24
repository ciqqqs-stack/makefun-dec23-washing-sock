#!/usr/bin/env python3
"""Funniest one-line excuse your washing machine would give for eating a sock."""
import os
from pathlib import Path

ENTRY = "I'm your washing machine, and I ate that sock because after 3 years of jeans, loose coins and bra hooks, you still blamed me for the clanking. Rent's due."


def validate(text: str) -> str:
    text = text.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert len(text) <= 160, f"entry is {len(text)} chars, limit is 160"
    assert text.startswith("I'm your washing machine"), "must be first person"
    assert "sock" in text.lower(), "must mention the sock"
    assert text.endswith((".", "!", "?")), "must end with punctuation"
    return text


def main() -> None:
    entry = validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)
    print(f"OK: {len(entry)} chars -> {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
