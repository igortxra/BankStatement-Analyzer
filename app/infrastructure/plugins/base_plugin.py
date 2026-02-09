"""
Base helpers for import plugins.

Plugins implement the ImporterPlugin port (app.core.ports.importer_plugin).
This module provides shared logic for reading file content.
"""
from pathlib import Path

from app.core.ports.importer_plugin import FilePathOrContent


def read_file_content(file: FilePathOrContent, filename: str = "") -> bytes:
    """
    Read raw bytes from file (path or bytes).

    Args:
        file: Either a path (str) or the file content (bytes).
        filename: Optional original filename (unused when file is path).

    Returns:
        File content as bytes.
    """
    if isinstance(file, bytes):
        return file
    path = Path(file)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    return path.read_bytes()


def get_filename_for_detection(file: FilePathOrContent, filename: str = "") -> str:
    """Return a filename string for support detection (e.g. extension)."""
    if isinstance(file, str):
        return Path(file).name
    return filename or ""
