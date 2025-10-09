# tests/test_calculadora.py
from src.calculadora import Calculadora

def test_soma():
    calc = Calculadora()
    resultado = calc.soma(2, 3)
    assert resultado == 5

def test_subtracao():
    calc = Calculadora()
    resultado = calc.subtracao(5, 3)
    assert resultado == 2