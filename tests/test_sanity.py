def add_two_numbers(a, b):
    return a + b


def test_add_two_numbers():
    assert add_two_numbers(2, 3) == 5


def test_add_two_numbers_negative_positive():
    assert add_two_numbers(-1, 1) == 0


def test_add_two_numbers_zero():
    assert add_two_numbers(0, 0) == 0

    
def test_add_two_numbers_negative():
    assert add_two_numbers(-5, -5) == -10
