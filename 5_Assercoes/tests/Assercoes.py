import pytest

# Asserções Básicas
def test_assercoes_basicas():
    #Igualdae
    assert 1 + 1 == 2

    #Diferença
    assert 1 + 1 != 3

    #Verdadeiro/Falso
    assert True
    assert not False

    #None
    assert None is None

    #Tipo
    assert isinstance("hello", str)

# Asserções com Mensagens
def test_assercoes_com_mensagens():
    result = 10 / 2
    assert result == 5, f"Esperando 5 mas obteve{result}"

# Asserções com Exceções
def test_excessoes():
    # Verifica se uma exceção é levantada
    with pytest.raises(ValueError):
        int("não é um número")

    # Verifica a mensagem da exceção
    with pytest.raises(ValueError, match="invalid literal"):
        int("xyz")

    # Verifica exceção específica
    with pytest.raises(ZeroDivisionError):
        1 / 0

# Asserções Avançadas
def test_assercoes_avancadas():
    # Listas
    lista = [1,2,3]
    assert 2 in lista
    assert 4 not in lista
    assert lista == [1,2,3]

    # Dicionários
    dicionario = {"a": 1, "b": 2}
    assert "a" in dicionario
    assert dicionario["a"] == 1

    # Aproximação para números float
    assert 0.1 + 0.2 == pytest.approx(0.3)

    # Comparação com tolerância
    assert 1.0001 == pytest.approx(1, abs=1e-3)