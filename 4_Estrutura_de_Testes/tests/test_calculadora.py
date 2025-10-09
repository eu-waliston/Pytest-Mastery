# tests/test_calculadora.py
import pytest
from src.calculadora import Calculadora

class TestCalculadora:
    def setup_method(self):
        self.calc = Calculadora()

    def teardown_method(self):
        del self.calc

    def test_soma_positivos(self):
        resultado = self.calc.soma(2, 3)
        assert resultado == 5

    def test_soma_negativos(self):
        resultado = self.calc.soma(-2, -3)
        assert resultado == -5

    def test_divisao_por_zero(self):
        with pytest.raises(ValueError):
            self.calc.divisao(10, 0)