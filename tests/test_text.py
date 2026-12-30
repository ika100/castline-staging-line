import pytest

from sandbox.text import (
    count_vowels,
    initials,
    is_palindrome,
    reverse_words,
    slugify,
    title_case,
    truncate,
    word_count,
)


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("hello world", "Hello World"),
        ("hELLO   wORLD\nagain", "Hello World Again"),
        ("  padded  ", "Padded"),
        ("", ""),
        ("   \t\n", ""),
    ],
)
def test_title_case(text, expected):
    assert title_case(text) == expected


@pytest.mark.parametrize(
    ("text", "slug"),
    [("Hello, World!", "hello-world"), ("  many   spaces ", "many-spaces"), ("", ""), ("Ä b", "b")],
)
def test_slugify(text, slug):
    assert slugify(text) == slug


def test_word_count():
    assert word_count("one two  three\nfour") == 4
    assert word_count("") == 0


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("one two three", "three two one"),
        ("  a \t b\nc ", "c b a"),
        ("single", "single"),
        ("", ""),
        ("  \n ", ""),
    ],
)
def test_reverse_words(text, expected):
    assert reverse_words(text) == expected


def test_truncate():
    assert truncate("short", 10) == "short"
    assert truncate("a long sentence", 8) == "a lon..."
    assert truncate("abcdef", 2) == ".."


def test_truncate_rejects_negative_limit():
    with pytest.raises(ValueError):
        truncate("x", -1)


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("hello world", 3),
        ("AEIOU aeiou", 10),
        ("rhythm", 0),
        ("y and Y", 1),
        ("", 0),
    ],
)
def test_count_vowels(text, expected):
    assert count_vowels(text) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("racecar", True),
        ("A man, a plan, a canal: Panama", True),
        ("12321", True),
        ("hello", False),
        ("ab", False),
        ("", True),
        ("?! ,", True),
    ],
)
def test_is_palindrome(text, expected):
    assert is_palindrome(text) is expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("hello world", "HW"),
        ("  portable   network graphics ", "PNG"),
        ("a\tb\nc", "ABC"),
        ("single", "S"),
        ("", ""),
        ("   \t\n", ""),
    ],
)
def test_initials(text, expected):
    assert initials(text) == expected
