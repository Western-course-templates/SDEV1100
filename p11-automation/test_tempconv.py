"""Tests for tempconv.py."""

import pytest

from tempconv import c_to_f, describe, f_to_c


@pytest.mark.parametrize("c, f", [(0, 32.0), (100, 212.0), (-40, -40.0), (37, 98.6)])
def test_c_to_f(c, f):
    assert c_to_f(c) == f


@pytest.mark.parametrize("f, c", [(32, 0.0), (212, 100.0), (-40, -40.0), (50, 10.0)])
def test_f_to_c(f, c):
    assert f_to_c(f) == c


@pytest.mark.parametrize(
    "f, word", [(-5, "freezing"), (32, "freezing"), (45, "cool"), (72, "warm"), (95, "hot")]
)
def test_describe(f, word):
    assert describe(f) == word
