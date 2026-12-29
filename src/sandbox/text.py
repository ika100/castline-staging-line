"""Text helpers."""

import re


def slugify(text: str) -> str:
    """Lower-case words joined by single hyphens: "Hello, World!" -> "hello-world"."""
    return "-".join(re.findall(r"[a-z0-9]+", text.lower()))


def word_count(text: str) -> int:
    """Number of whitespace-separated words."""
    return len(text.split())


def truncate(text: str, limit: int, ellipsis: str = "...") -> str:
    """Text cut to at most `limit` characters, ending in `ellipsis` when it was cut."""
    if limit < 0:
        raise ValueError("limit must not be negative")
    if len(text) <= limit:
        return text
    if limit <= len(ellipsis):
        return ellipsis[:limit]
    return text[: limit - len(ellipsis)] + ellipsis
