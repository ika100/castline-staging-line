from sandbox.first_b import first_line_b


def test_first_line_of_many():
    assert first_line_b("one\ntwo\nthree") == "one"


def test_single_line():
    assert first_line_b("only") == "only"


def test_strips_line_break():
    assert first_line_b("one\n") == "one"
    assert first_line_b("one\r\ntwo") == "one"


def test_empty_text():
    assert first_line_b("") == ""


def test_leading_blank_line():
    assert first_line_b("\nsecond") == ""
