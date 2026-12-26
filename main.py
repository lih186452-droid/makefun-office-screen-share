from pathlib import Path


ENTRY = "My boss shared his screen to 180 people, Googled 'how to tell if your boss hates you,' and typed it at 14 wpm."


def write_entry() -> Path:
    """Write the entry to /output, falling back to this repo's output folder."""
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY, encoding="utf-8")
        return primary
    except OSError:
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY, encoding="utf-8")
        return fallback


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
