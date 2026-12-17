import os
import sys

ENTRY = (
    "Production and its backups are now spotlessly empty; "
    "please enjoy complimentary tea while we grieve."
)


def validate_entry(text: str) -> None:
    """Ensure the entry is a clean single line within the 160-char gate."""
    if not text or text != text.strip():
        raise ValueError("Entry must not be empty or have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line")
    if len(text) > 160:
        raise ValueError(f"Entry exceeds 160 characters ({len(text)})")
    if "http://" in text or "https://" in text:
        raise ValueError("Entry must not contain URLs")


def main() -> int:
    validate_entry(ENTRY)
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if os.path.isdir(output_dir):
        try:
            with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(ENTRY + "\n")
        except OSError:
            pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
