from numb3rs import validate


def test_valid():
    assert validate("127.0.0.1") == True
    


def test_range():
    assert validate("256.1.1.1") == False
    assert validate("1.256.1.1") == False
    assert validate("1.1.256.1") == False
    assert validate("1.1.1.256") == False     # ⚠️ thêm cả trường hợp số SAI nằm ở vị trí 2, 3, 4


def test_format():
    assert validate("1.1.1") == False         # thiếu số
    assert validate("1.1.1.1.1") == False    # thừa số
    assert validate("1.1.a.1") == False      # chữ cái