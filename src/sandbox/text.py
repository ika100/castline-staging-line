"""Text helpers."""

import re


def slugify(text: str) -> str:
    """Lower-case words joined by single hyphens: "Hello, World!" -> "hello-world"."""
    return "-".join(re.findall(r"[a-z0-9]+", text.lower()))


def word_count(text: str) -> int:
    """Number of whitespace-separated words."""
    return len(text.split())


def title_case(text: str) -> str:
    """Each word upper-case first letter, rest lower-case, joined by single spaces."""
    return " ".join(word[:1].upper() + word[1:].lower() for word in text.split())


def reverse_words(text: str) -> str:
    """Whitespace-separated words in reverse order, joined by single spaces."""
    return " ".join(reversed(text.split()))


def count_vowels(text: str) -> int:
    """Number of the letters a, e, i, o and u in `text`, upper or lower case."""
    return sum(1 for char in text.lower() if char in "aeiou")


def is_palindrome(text: str) -> bool:
    """Whether `text` reads the same backwards, ignoring case and non-alphanumerics."""
    chars = [char for char in text.lower() if char.isalnum()]
    return chars == chars[::-1]


def initials(text: str) -> str:
    """First character of every whitespace-separated word, upper-case, joined."""
    return "".join(word[0] for word in text.split()).upper()


def truncate(text: str, limit: int, ellipsis: str = "...") -> str:
    """Text cut to at most `limit` characters, ending in `ellipsis` when it was cut."""
    if limit < 0:
        raise ValueError("limit must not be negative")
    if len(text) <= limit:
        return text
    if limit <= len(ellipsis):
        return ellipsis[:limit]
    return text[: limit - len(ellipsis)] + ellipsis
