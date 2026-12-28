from unittest.mock import Mock
import pytest


def test_return_value_static():
    mock = Mock()

    mock.fetch.return_value = "STATIC"

    assert mock.fetch() == "STATIC"
    assert mock.fetch() == "STATIC"
    assert mock.fetch() == "STATIC"


def test_side_effect_sequence():
    mock = Mock()

    mock.fetch.side_effect = ["A", "B", "C"]

    assert mock.fetch() == "A"
    assert mock.fetch() == "B"
    assert mock.fetch() == "C"


def test_side_effect_exception():
    mock = Mock()

    mock.fetch.side_effect = RuntimeError("Boom")

    with pytest.raises(RuntimeError, match="Boom"):
        mock.fetch()


def test_side_effect_function():
    def fetch(value):
        return value.upper()

    mock = Mock()

    mock.fetch.side_effect = fetch

    assert mock.fetch("hello") == "HELLO"