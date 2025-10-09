import pytest

class TestDatabase:
    @classmethod
    def setup_class(cls):
        # Executa uma vez antes de todos os testes da classe
        cls.db_connection = connect_to_database()

    @classmethod
    def teardown_class(cls):
        # Executa uma vez depois de todos os testes da classe
        cls.db_connection.close()

    def setup_method(self):
        # Executa antes de cada teste
        self.transaction = self.db_connection.begin()

    def teardown_method(self):
        # Executa depois de casa teste
        self.transaction.rollback()
