from pathlib import Path
import subprocess
import sys


EXPECTED = "My boss shared his screen to 180 people, Googled 'how to tell if your boss hates you,' and typed it at 14 wpm."
EXPECTED_CHARACTERS = 110
EXPECTED_WORDS = 23


def test_entry() -> None:
    repo = Path(__file__).resolve().parent
    subprocess.run([sys.executable, str(repo / "main.py")], cwd=repo, check=True)

    candidates = [Path("/output/entry.txt"), repo / "output" / "entry.txt"]
    written = next((path for path in candidates if path.is_file()), None)
    assert written is not None, "main.py did not create an output file"

    actual = written.read_text(encoding="utf-8")
    assert actual == EXPECTED, f"unexpected entry content: {actual!r}"
    assert len(actual) == EXPECTED_CHARACTERS, f"unexpected character count: {len(actual)}"
    assert len(actual.split()) == EXPECTED_WORDS, f"unexpected word count: {len(actual.split())}"


if __name__ == "__main__":
    test_entry()
    print("OK")
