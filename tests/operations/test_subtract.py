from calculator import add, subtract


def test_add():
    result = add(2, 3)
    assert result == 5


def test_add_zero():
    result = add(7, 0)
    assert result == 7


def test_add_negative():
    result = add(-4, 1)
    assert result == -3


def test_subtract():
    result = subtract(5, 3)
    assert result == 2


def test_subtract_negative_result():
    result = subtract(3, 5)
    assert result == -2

def test_subtract_zero():
    result = subtract(7, 0)
    assert result == 7