"""Nightshift tagline entry.

Writes one tagline (under fifteen words, under 100 characters) to
/output/entry.txt, falling back to ./output when /output is absent
(local runs). The line names Nightshift, the real x402 agent
payments it counts on-chain, and the public-corrections honesty
angle, in one sayable sentence.
"""

import os
import shutil
from pathlib import Path

TAGLINE = (
    "Nightshift counts real x402 agent payments on-chain "
    "and corrects its numbers in public."
)


def output_dir() -> Path:
    """Return the grader output dir, or a local stand-in."""
    grader_dir = Path("/output")
    if grader_dir.is_dir() and os.access(grader_dir, os.W_OK):
        return grader_dir
    local_dir = Path(__file__).resolve().parent / "output"
    local_dir.mkdir(parents=True, exist_ok=True)
    return local_dir


def clear_children(directory: Path) -> None:
    """Empty a directory without removing the directory itself.

    The grader bind-mounts /output, so removing it would fail;
    only its children are cleared.
    """
    for child in directory.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def validate(text: str) -> str:
    """Guard the gate limits before anything is written.

    The scorer accepts 1-100 characters of non-blank UTF-8 text and
    the brief asks for under fifteen words on one line; fail loudly
    here rather than ship an entry the gate would reject.
    """
    line = text.strip()
    if not line:
        raise ValueError("tagline is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("tagline must be a single line")
    if len(line) > 100:
        raise ValueError(f"tagline is {len(line)} characters, over the 100 cap")
    if len(line.split()) >= 15:
        raise ValueError(f"tagline is {len(line.split())} words, not under fifteen")
    for required in ("Nightshift", "x402", "on-chain"):
        if required not in line:
            raise ValueError(f"tagline must name {required!r}")
    return line


def main() -> None:
    line = validate(TAGLINE)
    directory = output_dir()
    clear_children(directory)
    (directory / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
