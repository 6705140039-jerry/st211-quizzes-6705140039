from unittest.mock import Mock


def double(x):
    return x * 2


def test_side_effect_function():
    mock = Mock()

    mock.calculate.side_effect = double

    assert mock.calculate(5) == 10


def test_function_changed_to_triple():
    def triple(x):
        return x * 3

    mock = Mock()

    mock.calculate.side_effect = triple

    assert mock.calculate(5) == 15


def test_return_value_does_not_run_function():
    mock = Mock()

    mock.calculate.return_value = 10

    assert mock.calculate(5) == 10
    assert mock.calculate(100) == 10