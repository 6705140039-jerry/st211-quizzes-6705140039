from unittest.mock import Mock
import pytest


def test_side_effect_exception():
    mock = Mock()

    mock.login.side_effect = ValueError(
        "Invalid credentials"
    )

    with pytest.raises(ValueError):
        mock.login()


def test_wrong_expected_exception_fails():
    mock = Mock()

    mock.login.side_effect = RuntimeError(
        "Invalid credentials"
    )

    with pytest.raises(RuntimeError):
        mock.login()


def test_exception_message():
    mock = Mock()

    mock.login.side_effect = ValueError(
        "Invalid credentials"
    )

    with pytest.raises(
        ValueError, match="Invalid credentials"
    ):
        mock.login()