from twttr import shorten

def test_shorten():
    assert shorten("Hello World") == "Hll Wrld"
    assert shorten("Python Programming") == "Pythn Prgrmmng"
    assert shorten("AEIOUaeiou") == ""
    assert shorten("This is a test.") == "Ths s  tst."
    assert shorten("") == ""


def test_uppercase():
    assert shorten("HELLO") == "HLL"
    assert shorten("WORLD") == "WRLD"
    assert shorten("AEIOU") == ""
    assert shorten("PYTHON") == "PYTHN"

def test_numbers_and_symbols():
    assert shorten("12345") == "12345"
    assert shorten("!@#$%^&*()") == "!@#$%^&*()"
    assert shorten("Hello123") == "Hll123"
    assert shorten("Python!@#") == "Pythn!@#"

def test_punctuation():
    assert shorten("Hello, World!") == "Hll, Wrld!"
    assert shorten("Python is great.") == "Pythn s grt."
    assert shorten("This is a test!") == "Ths s  tst!"
    assert shorten("AEIOUaeiou.") == "."