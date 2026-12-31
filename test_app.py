import pytest

from app import add, subtract


def test_add():
    assert add(2, 3) == 5


def test_add_rejects_text():
    with pytest.raises(TypeError):
        add("2", 3)


def test_subtract():
    assert subtract(5, 3) == 2


def test_subtract_rejects_text():
    with pytest.raises(TypeError):
        subtract("5", 3)
