"""Entrypoint for the 'Your Pillow Texts You at Midnight' v2 submission."""

import os
import re
import sys
from pathlib import Path

ENTRY_TEXT = (
    "I absorbed five years of drool, and you're unboxing bamboo memory foam tonight."
)
MAX_LENGTH = 140
MIN_WORDS = 12
MAX_WORDS = 14
URL_PATTERN = re.compile(
    r"(?:https?://|www\.|mailto:|[a-z0-9-]+\.(?:com|org|net|io|co|gg|me|ly)/?)",
    re.IGNORECASE,
)


def validate_entry(text: str) -> None:
    """Validate single-line format, length, word count, punctuation, and no URLs."""
    if not text or text != text.strip():
        raise ValueError("Entry must be non-empty without leading or trailing spaces.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"Entry exceeds {MAX_LENGTH} characters ({len(text)}).")
    words = text.split()
    if not (MIN_WORDS <= len(words) <= MAX_WORDS):
        raise ValueError(
            f"Entry must have {MIN_WORDS}-{MAX_WORDS} words (got {len(words)})."
        )
    if not text.endswith("."):
        raise ValueError("Entry must end with a period.")
    if URL_PATTERN.search(text):
        raise ValueError("Entry must not contain a URL.")


def resolve_output_dir() -> Path:
    """Return MAKEFUN_OUTPUT_DIR when non-blank, otherwise fallback to /output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(env_dir) if env_dir else Path("/output")


def write_output_file(text: str) -> None:
    """Write the exact entry text to <output_dir>/entry.txt without failing exit."""
    output_dir = resolve_output_dir()
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    except OSError as exc:
        print(f"warning: could not write entry.txt: {exc}", file=sys.stderr)


def main() -> int:
    validate_entry(ENTRY_TEXT)
    print(ENTRY_TEXT)
    write_output_file(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
