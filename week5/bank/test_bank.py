from bank import value

def test_value():
    assert value("hello") == 0
    assert value("Hello") == 0
    assert value("HELLO") == 0
    assert value("hi") == 20
    assert value("Hi") == 20
    assert value("HI") == 20
    assert value("hey") == 100
    assert value("Hey") == 100
    assert value("HEY") == 100

def test_value_with_whitespace():
    assert value("   hello   ") == 0
    assert value("   Hello   ") == 0
    assert value("   HELLO   ") == 0
    assert value("   hi   ") == 20
    assert value("   Hi   ") == 20
    assert value("   HI   ") == 20
    assert value("   hey   ") == 100
    assert value("   Hey   ") == 100
    assert value("   HEY   ") == 100

def test_value_with_non_string_input():
    assert value(123) == 100
    assert value(None) == 100
    assert value(True) == 100
    assert value(False) == 100


