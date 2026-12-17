import os
from pathlib import Path

ENTRY_LINE = (
    "I mistook production for staging and emptied every table; "
    "please accept this polite note in lieu of data."
)


def write_output(line: str) -> None:
    """Write entry.txt to MAKEFUN_OUTPUT_DIR or /output if available."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target_dir = Path(output_dir)
    if not target_dir.is_dir():
        return
    try:
        (target_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    except OSError:
        pass


def validate_entry(line: str) -> str:
    """Ensure the entry is a clean single line within 160 chars and without URLs."""
    if not line or line != line.strip():
        raise ValueError("Entry must be non-empty with no leading/trailing whitespace.")
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single line.")
    if len(line) > 160:
        raise ValueError(f"Entry exceeds 160 characters ({len(line)}).")
    if "http://" in line or "https://" in line:
        raise ValueError("Entry must not contain URLs.")
    return line


def main() -> None:
    line = validate_entry(ENTRY_LINE)
    print(line)
    write_output(line)


if __name__ == "__main__":
    main()
