import pytest
from calculadora import Calculadora

@pytest.fixture
def calc():
    return Calculadora()

def test_suma(calc):
    assert calc.suma(2, 3) == 5
    assert calc.suma(-1, 1) == 0
    assert calc.suma(0, 0) == 0
    assert calc.suma(2.5, 1.5) == 4.0

def test_resta(calc):
    assert calc.resta(5, 2) == 3
    assert calc.resta(-1, -1) == 0
    assert calc.resta(0, 5) == -5
    assert calc.resta(3.5, 1.5) == 2.0

def test_divide_normal(calc):
    assert calc.divide(10, 2) == 5
    assert calc.divide(-10, 2) == -5
    assert calc.divide(0, 5) == 0
    assert calc.divide(7.5, 2.5) == 3.0

def test_divide_por_cero(calc):
    with pytest.raises(ValueError, match="División por cero no permitida"):
        calc.divide(10, 0)