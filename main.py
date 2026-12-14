"""Bounty entry for make.fun: "The Honest Excuse".

Writes a single-line excuse for missing a work deadline to entry.txt in the
configured output directory.
"""

import os
from pathlib import Path

# Chosen over punchier "didn't start" jokes because a boss might actually
# accept this: it owns the miss without blaming anyone and names a familiar
# workplace delusion—mistaking days of anxious preoccupation for real progress.
# Cut early filler ("thought about this task intensely for three days") down
# to deadpan conversational cadence that lands on "until you asked to see it."
EXCUSE = (
    "I worried about this all week, which felt like working on it "
    "until you asked to see it."
)


def validate_excuse(line: str) -> str:
    """Ensure the excuse is a single non-blank line within 280 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("Excuse must be a single line with no line breaks.")
    if not (1 <= len(line) <= 280):
        raise ValueError(
            f"Excuse length must be 1-280 characters, got {len(line)}."
        )
    if not line.strip():
        raise ValueError("Excuse must not be whitespace-only.")
    return line


def main() -> None:
    line = validate_excuse(EXCUSE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{line}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
