from pathlib import Path

MAX_ENTRY_LENGTH = 200

ENTRY = (
    'All November on the late bus, I kept Daft Punk\'s "Something About Us" '
    'on repeat in my headphones, never skipping the intro before '
    '"It might not be the right time" at 1:17.'
)


def _validate_entry(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be a single line without embedded line breaks.")
    if not 1 <= len(entry) <= MAX_ENTRY_LENGTH:
        raise ValueError(
            f"Entry must be 1-{MAX_ENTRY_LENGTH} characters long, got {len(entry)}."
        )


def main(output_path: str | Path = Path("/output/entry.txt")) -> Path:
    _validate_entry(ENTRY)
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"{ENTRY}\n", encoding="utf-8")
    return path


if __name__ == "__main__":
    main()
