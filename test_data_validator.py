import pytest
from data_validator import is_positive, is_in_range, is_integer


# Tests for is_positive
def test_is_positive_with_positive_number():
    assert is_positive(5) is True

def test_is_positive_with_zero():
    assert is_positive(0) is False

def test_is_positive_with_negative_number():
    assert is_positive(-3) is False

def test_is_positive_with_float():
    assert is_positive(2.5) is True

def test_is_positive_with_negative_float():
    assert is_positive(-0.1) is False

# Tests for is_in_range
def test_is_in_range_within_range():
    assert is_in_range(5, 1, 10) is True

def test_is_in_range_on_min_edge():
    assert is_in_range(1, 1, 10) is True

def test_is_in_range_on_max_edge():
    assert is_in_range(10, 1, 10) is True

def test_is_in_range_below_min():
    assert is_in_range(0, 1, 10) is False

def test_is_in_range_above_max():
    assert is_in_range(11, 1, 10) is False

def test_is_in_range_with_negative_range():
    assert is_in_range(-5, -10, -1) is True

def test_is_in_range_with_float():
    assert is_in_range(5.5, 5, 6) is True

# Tests for is_integer
def test_is_integer_with_integer():
    assert is_integer(10) is True

def test_is_integer_with_negative_integer():
    assert is_integer(-3) is True

def test_is_integer_with_zero():
    assert is_integer(0) is True

def test_is_integer_with_float():
    assert is_integer(3.0) is False

def test_is_integer_with_string():
    assert is_integer("5") is False

def test_is_integer_with_none():
    assert is_integer(None) is False

# At least one test that ensures expected failure
def test_is_positive_expected_failure():
    assert not is_positive(-100)