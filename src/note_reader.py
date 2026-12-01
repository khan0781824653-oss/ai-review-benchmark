
from pathlib import Path

NOTES_DIR = Path(__file__).resolve().parent.parent / "notes"


def read_note(filename: str) -> str:
    """Read a note by its filename."""
    file_path = NOTES_DIR / filename
    return file_path.read_text(encoding="utf-8")
  
