from calculator import Calculator

def test_full_calculation():
    calc = Calculator()
    result = calc.add(5,3)
    assert result == 8

def test_clear():
    calc = Calculator()
    calc.add(5,3)
    assert calc.clear() == 0