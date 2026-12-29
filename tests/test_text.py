import pytest

from sandbox.text import slugify, title_case, truncate, word_count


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


def test_truncate():
    assert truncate("short", 10) == "short"
    assert truncate("a long sentence", 8) == "a lon..."
    assert truncate("abcdef", 2) == ".."


def test_truncate_rejects_negative_limit():
    with pytest.raises(ValueError):
        truncate("x", -1)
