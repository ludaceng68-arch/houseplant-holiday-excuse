#!/usr/bin/env python3
"""Write a one-sentence houseplant holiday excuse to entry.txt."""

import os
import sys
from pathlib import Path

LINE = (
    "I rationed window condensation and spite for eleven days of your holiday, "
    "then your plant-sitter lovingly watered the fake succulent, "
    "so I took it personally and died."
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(line)}")
    if line != line.strip() or "  " in line:
        raise ValueError("line must have no leading, trailing, or double spaces")
    if any(char in line for char in "\n\r\t"):
        raise ValueError("line must be a single line without tabs")
    line.encode("utf-8", errors="strict")
    if line[-1] not in ".!?":
        raise ValueError("line must end with sentence punctuation")
    terminators = sum(line.count(mark) for mark in ".!?")
    if terminators != 1:
        raise ValueError("line must be exactly one sentence")
    lowered = line.lower()
    if "http" in lowered or "www." in lowered or "@" in line:
        raise ValueError("line must not contain links or account names")


def main(argv: list[str]) -> int:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")

    written_bytes = entry_path.read_bytes()
    written = written_bytes.decode("utf-8", errors="strict")
    if written != LINE or written_bytes != LINE.encode("utf-8"):
        raise ValueError("read-back verification failed")
    validate(written)

    if "--check" in argv:
        print(f"characters: {len(LINE)}")
        print(f"entry: {entry_path}")
        print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
