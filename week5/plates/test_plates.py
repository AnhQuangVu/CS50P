from plates import is_valid

def test_starts_with_two_letters():
    assert is_valid("AB123") == True
    assert is_valid("XY456") == True
    assert is_valid("A1B2C3") == False
    assert is_valid("1AB23") == False

def test_length():
    assert is_valid("A") == False
    assert is_valid("AB") == True
    assert is_valid("ABCDEF") == True
    assert is_valid("ABCDEFG") == False

def test_number_position():
    assert is_valid("AB123") == True
    assert is_valid("AB12C") == False
    assert is_valid("A1B2C3") == False
    assert is_valid("ABCD12") == True

def test_zero():
    assert is_valid("AB012") == False
    assert is_valid("AB120") == True
    assert is_valid("A0B12") == False
    assert is_valid("AB001") == False

def test_punctuation():
    assert is_valid("AB!23") == False
    assert is_valid("AB@12") == False
    assert is_valid("AB#45") == False
    assert is_valid("AB$67") == False