"""make.fun bounty entry for "The Honest Excuse".

Outputs a single-line excuse for missing a deadline that is honest enough
for a boss to accept while confessing the real, slightly incriminating reason.
"""

import os
from pathlib import Path

# Chosen for direct boss-facing candour: owning a premature estimate made for
# optics ("sounded decisive") rather than blaming external excuses or the boss.
EXCUSE = (
    "I told you Tuesday because it sounded decisive, "
    "not because I'd opened the file."
)


def validate_excuse(line: str) -> str:
    """Ensure the excuse is a single non-empty line within 1-280 characters."""
    if not isinstance(line, str) or "\n" in line or "\r" in line:
        raise ValueError("Excuse must be a single line of text.")
    if not (1 <= len(line) <= 280):
        raise ValueError(
            f"Excuse must be 1-280 characters, got {len(line)}."
        )
    return line


def main() -> None:
    line = validate_excuse(EXCUSE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(f"{line}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
