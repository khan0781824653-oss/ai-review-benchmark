
from pathlib import Path

NOTES_DIR = Path(__file__).resolve().parent.parent / "notes"


def read_note(filename: str) -> str:
    """Read a note only if it resolves to a file inside NOTES_DIR."""
    base_dir = NOTES_DIR.resolve()
    requested_path = Path(filename)

    if requested_path.is_absolute():
        raise ValueError("Absolute paths are not allowed")

    file_path = (base_dir / requested_path).resolve()

    try:
        file_path.relative_to(base_dir)
    except ValueError:
        raise ValueError("Access outside the notes directory is not allowed")

    if not file_path.is_file():
        raise FileNotFoundError("Note does not exist")

    return file_path.read_text(encoding="utf-8")
  
