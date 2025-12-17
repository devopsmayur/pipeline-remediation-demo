from app.calculator import add


def test_add_two_numbers():
    assert add(2, 2) == 4


def test_add_negative_number():
    assert add(5, -1) == 4
