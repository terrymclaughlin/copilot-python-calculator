import sys
import pytest
from calculator import add, subtract, multiply, divide


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0.5, 0.5) == 1.0


def test_subtract():
    assert subtract(10, 4) == 6
    assert subtract(0, 5) == -5


def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(-2, 5) == -10
    assert multiply(0, 99) == 0


def test_divide():
    assert divide(10, 2) == 5.0
    assert divide(7, 2) == 3.5


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(5, 0)


def test_invalid_input():
    with pytest.raises(TypeError):
        add("a", 1)
    with pytest.raises(TypeError):
        subtract(1, None)
    with pytest.raises(TypeError):
        multiply("x", "y")
    with pytest.raises(TypeError):
        divide(10, "2")


# Large number tests (resolves #1)

def test_add_large_numbers():
    large = sys.maxsize
    assert add(large, large) == large * 2
    assert add(large, 1) == large + 1
    assert add(-large, large) == 0


def test_subtract_large_numbers():
    large = sys.maxsize
    assert subtract(large, large) == 0
    assert subtract(large, 1) == large - 1
    assert subtract(-large, -large) == 0


def test_multiply_large_numbers():
    large = sys.maxsize
    assert multiply(large, 2) == large * 2
    assert multiply(large, 0) == 0
    assert multiply(-large, -1) == large


def test_divide_large_numbers():
    large = sys.maxsize
    assert divide(large, large) == 1.0
    assert divide(large, 1) == float(large)
    assert divide(large * 2, 2) == float(large)


def test_large_float_precision():
    big = 1e15
    assert add(big, 1.0) == big + 1.0
    assert subtract(big, 1.0) == big - 1.0
    assert multiply(big, 2.0) == big * 2.0
    assert divide(big, 1e5) == pytest.approx(1e10)


def test_mixed_large_small_operands():
    large = sys.maxsize
    assert add(large, 1) > large
    assert subtract(large, large - 1) == 1
    assert multiply(large, 1) == large
    assert divide(large, large) == 1.0
