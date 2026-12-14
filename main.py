#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse — program/v1 entry."""
import os

TEXT = "Sorry I'm late, my GPS rerouted me through a parade and I accidentally became the grand marshal."


def validate(text):
    """Check the entry against the gate: non-empty, <=160 chars,
    single line, single sentence."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) > 160:
        raise ValueError("entry exceeds 160 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    endings = sum(text.count(p) for p in ".!?")
    if endings != 1 or not text.endswith((".", "!", "?")):
        raise ValueError("entry must be a single sentence ending with punctuation")
    return True


def main():
    validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
