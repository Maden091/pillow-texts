import os
from pathlib import Path

LINE = "I kept your head up through three breakups, and you're leaving me for a Marriott."


def write_output(text: str) -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target_dir = Path(output_dir)
    if not target_dir.is_dir():
        return
    try:
        (target_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass


def validate_line(text: str) -> str:
    if not text or "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single non-empty line.")
    if len(text) > 140:
        raise ValueError(f"Entry exceeds 140 characters ({len(text)}).")
    if not text.endswith("."):
        raise ValueError("Entry must end with a period.")
    lowered = text.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("Entry must not contain a URL.")
    return text


def main() -> int:
    line = validate_line(LINE)
    print(line)
    write_output(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
