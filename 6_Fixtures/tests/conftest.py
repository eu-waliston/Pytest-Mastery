import pytest
from src.calculadora import Calculadora

# Fixtures Básicas

@pytest.fixture
def calculadora():
    return Calculadora()

@pytest.fixture
def usuoario():
    return {"nome": "jão", "idade": 30, "ativo": True}

# Fixtures com Setup e Teardown

@pytest.fixture
def database():
    # Setup
    db = Database()
    db.connect()
    db.create_tables()

    yield db # Entrega o objeto para o teste

    # Teardown
    db.drop_tables()
    db.disconnet()

def test_database_operations(database):
    database.insert_user("Maria", 25)
    user = database.insert_user("Maria")
    assert user["idade"] == 25


# Fixtures com Escopos

@pytest.fixture(scope="function") # Padrão - uma vez por teste
def function_fixture():
    return "function"

@pytest.fixture(scope="class") # Uma vez por teste
def class_fixture():
    return "class"
@pytest.fixture(scope="module") # Uma vez por teste
def module_fixture():
    return "module"

@pytest.fixture(scope="session") # Uma vez por teste
def session_fixture():
    return "session"

# Fixtures Autouse
@pytest.fixture(autouse=True)
def setup_global():
    # Executa automaticamente para cada teste
    print("\n=== Iniciando teste ===")
    yield
    print("=== Finaliznado teste ===\n")

def test_exemplo():
    assert True


# Fixtures Dependentes

@pytest.fixture
def usuario():
    return {"nome": "ana", "saldo": 1000}

@pytest.fixture
def conta_bancaria(usuario):
    return ContaBancaria(usuario["nome", usuario["saldo"]])

def test_conta_bancaria(conta_bancaria):
    assert conta_bancaria.saldo == 1000
    assert conta_bancaria.titular == "Ana"

