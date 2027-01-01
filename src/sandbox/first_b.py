"""First-line helper."""


def first_line_b(text: str) -> str:
    """Return the first line of text without its line break, or an empty text."""
    lines = text.splitlines()
    return lines[0] if lines else ""
