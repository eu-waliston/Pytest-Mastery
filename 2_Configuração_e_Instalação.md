## Instalação

```bash

pip install pytest
pip install pytest-cov  # Para cobertura de código
pip install pytest-mock  # Para mocking
pip install pytest-xdist  # Para testes paralelos

```

## Verificação da Instalação

```bash

pytest --version

```

## Estrutura Básica de Projeto

```bash

meu_projeto/
├── src/
│   ├── __init__.py
│   └── calculadora.py
├── tests/
│   ├── __init__.py
│   ├── test_calculadora.py
│   └── conftest.py
├── setup.py
└── pytest.ini

```
