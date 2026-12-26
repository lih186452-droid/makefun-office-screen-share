from pathlib import Path


ENTRY = "My boss shared his screen to 180 people, Googled 'how to tell if your boss hates you,' and typed it at 14 wpm."


def write_entry() -> Path:
    """Write the unchanged entry to /output, or use a local fallback on I/O errors."""
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY, encoding="utf-8")
        return primary
    except OSError:
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        try:
            fallback.parent.mkdir(parents=True, exist_ok=True)
            fallback.write_text(ENTRY, encoding="utf-8")
        except OSError as error:
            raise OSError(f"Could not write entry to {primary} or {fallback}") from error
        return fallback


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
