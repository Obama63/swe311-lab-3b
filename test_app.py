import pytest

from app import add


def test_add():
    assert add(2, 3) == 5


def test_add_rejects_text():
    with pytest.raises(TypeError):
        add("2", 3)
