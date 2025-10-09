import pytest
from src.calculadora import Calculadora

def test_soma_com_fixture(calculadora):
    resultado = calculadora.soma(2,3)
    assert resultado == 5

def test_usuario_com_fixture(usuario):
    assert usuario["nome"] == "João"
    assert usuario["idade"] == 30
    assert usuario["ativo"] is True