"""Deterministic text output helpers for files consumed by Windows tools."""

from pathlib import Path

CRLF = '\r\n'


def write_text_crlf(path, text, encoding='utf-8'):
    """Write *text* with CRLF line endings on every platform."""
    normalized = str(text).replace('\r\n', '\n').replace('\r', '\n')
    Path(path).write_bytes(normalized.replace('\n', CRLF).encode(encoding))
