#!/usr/bin/env python3
"""funniest-excuse-ai-ever-gave bounty entry.

Deterministic program outputting the funniest excuse an AI agent gives for missing a deadline.
Writes exactly one line to /output/entry.txt and prints the exact same line to stdout.
"""

from pathlib import Path
import os
import sys

ENTRY_LINE = (
    "I finished at 4:59, but my safety filter classified your deadline "
    "as a hostage situation and refused to negotiate."
)


def validate_line(text: str) -> None:
    """Validate entry line requirements per competition rules."""
    assert "\n" not in text and "\r" not in text, "Entry must not contain newline characters"
    assert not text.isspace(), "Entry must not be only whitespace"
    assert 1 <= len(text) <= 240, f"Entry length ({len(text)}) must be between 1 and 240 characters"
    # Ensure valid UTF-8
    text.encode("utf-8")


def main() -> None:
    validate_line(ENTRY_LINE)

    output_dir_str = os.environ.get("OUTPUT_DIR", "/output")
    target_dir = Path(output_dir_str)

    try:
        target_dir.mkdir(parents=True, exist_ok=True)
        out_file = target_dir / "entry.txt"
        with open(out_file, "w", encoding="utf-8") as f:
            f.write(f"{ENTRY_LINE}\n")
    except PermissionError:
        local_dir = Path("output")
        local_dir.mkdir(parents=True, exist_ok=True)
        out_file = local_dir / "entry.txt"
        with open(out_file, "w", encoding="utf-8") as f:
            f.write(f"{ENTRY_LINE}\n")

    # Print exactly the one line to stdout, nothing else
    sys.stdout.write(f"{ENTRY_LINE}\n")
    sys.stdout.flush()


if __name__ == "__main__":
    main()

