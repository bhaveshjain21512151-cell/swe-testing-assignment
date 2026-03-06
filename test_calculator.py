from calculator import Calculator
import pytest

calc = Calculator()

def test_add():
    assert calc.add(5,3) == 8

def test_subtract():
    assert calc.subtract(10,4) == 6

def test_multiply():
    assert calc.multiply(6,7) == 42

def test_divide():
    assert calc.divide(8,2) == 4

def test_negative():
    assert calc.add(-5,-3) == -8

def test_decimal():
    assert calc.multiply(2.5,2) == 5

def test_large():
    assert calc.add(1000000,2000000) == 3000000

def test_divide_by_zero():
    with pytest.raises(ValueError):
        calc.divide(5,0)