from unittest.mock import Mock


def test_return_value():
    mock = Mock()

    mock.get_status.return_value = "OK"

    assert mock.get_status() == "OK"


def test_return_value_changed():
    mock = Mock()

    mock.get_status.return_value = "FAILED"

    assert mock.get_status() == "FAILED"


def test_return_value_repeated():
    mock = Mock()

    mock.get_status.return_value = "OK"

    assert mock.get_status() == "OK"
    assert mock.get_status() == "OK"
    assert mock.get_status() == "OK"


def test_return_value_integer():
    mock = Mock()

    mock.get_status.return_value = 123

    assert mock.get_status() == 123