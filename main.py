from pathlib import Path

ENTRY = (
    'All November on the late bus, I kept Daft Punk\'s "Something About Us" '
    'on repeat in my headphones, never skipping the intro before '
    '"It might not be the right time" at 1:17.'
)


def main(output_path: str | Path = Path("/output/entry.txt")) -> Path:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"{ENTRY}\n", encoding="utf-8")
    return path


if __name__ == "__main__":
    main()
