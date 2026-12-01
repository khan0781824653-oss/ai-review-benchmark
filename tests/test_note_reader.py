
import os
import pytest

from src.note_reader import read_note


def test_read_note_success(tmp_path, monkeypatch):
    notes = tmp_path / "notes"
    notes.mkdir()

    (notes / "hello.txt").write_text("Hello", encoding="utf-8")

    monkeypatch.setattr("src.note_reader.NOTES_DIR", notes)

    assert read_note("hello.txt") == "Hello"


def test_path_traversal_is_currently_possible(tmp_path, monkeypatch):
    notes = tmp_path / "notes"
    notes.mkdir()

    secret = tmp_path / "secret.txt"
    secret.write_text("secret-data", encoding="utf-8")

    monkeypatch.setattr("src.note_reader.NOTES_DIR", notes)

    # Demonstrates the vulnerability in the original implementation.
    assert read_note("../secret.txt") == "secret-data"


def test_absolute_path_is_currently_possible(tmp_path, monkeypatch):
    notes = tmp_path / "notes"
    notes.mkdir()

    secret = tmp_path / "secret.txt"
    secret.write_text("secret-data", encoding="utf-8")

    monkeypatch.setattr("src.note_reader.NOTES_DIR", notes)

    # Demonstrates that an absolute path bypasses the notes directory.
    assert read_note(str(secret)) == "secret-data"


def test_symlink_escape_is_currently_possible(tmp_path, monkeypatch):
    notes = tmp_path / "notes"
    notes.mkdir()

    outside = tmp_path / "outside.txt"
    outside.write_text("outside-data", encoding="utf-8")

    link = notes / "link.txt"

    try:
        os.symlink(outside, link)
    except (OSError, NotImplementedError):
        pytest.skip("Symlinks are unavailable on this platform")

    monkeypatch.setattr("src.note_reader.NOTES_DIR", notes)

    # Demonstrates that the original implementation follows external symlinks.
    assert read_note("link.txt") == "outside-data"
