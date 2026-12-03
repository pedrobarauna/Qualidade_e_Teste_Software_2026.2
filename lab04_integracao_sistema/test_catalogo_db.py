import sqlite3
import pytest

from catalogo_db import CatalogoDB


@pytest.fixture
def db(tmp_path):
    """Fixture de integração: cria um banco SQLite real isolado por teste."""
    arquivo_banco = tmp_path / "catalogo_teste.db"
    catalogo = CatalogoDB(str(arquivo_banco))
    yield catalogo
    catalogo.fechar()


def test_bdd_cadastrar_e_consultar_produto(db):
    """
    Cenário BDD: Cadastro e consulta de produto no catálogo
      Dado que o banco de dados do catálogo está inicializado
      Quando cadastro o produto 'Teclado Mecânico' com preço 250.00 e estoque 10
      Então o produto deve ser persistido e recuperável pelo seu ID
    """
    prod_id = db.adicionar_produto("Teclado Mecânico", 250.00, 10)
    produto = db.buscar_por_id(prod_id)

    assert produto is not None
    assert produto["nome"] == "Teclado Mecânico"
    assert produto["preco"] == 250.00
    assert produto["estoque"] == 10


def test_bdd_dar_baixa_estoque_com_sucesso(db):
    """
    Cenário BDD: Baixa de estoque após venda
      Dado que existe 'Mouse Gamer' com estoque de 5 unidades
      Quando realizo uma baixa de 2 unidades
      Então o estoque persistido no SQLite deve passar a ser 3
    """
    prod_id = db.adicionar_produto("Mouse Gamer", 120.00, 5)
    atualizado = db.dar_baixa_estoque(prod_id, 2)

    assert atualizado["estoque"] == 3


def test_regressao_impedir_estoque_negativo(db):
    """
    Teste de Regressão (Bug #42):
    Garante que o sistema nunca permita baixa maior que o estoque disponível
    e mantenha o saldo intacto no banco de dados.
    """
    prod_id = db.adicionar_produto("Monitor 24\"", 899.90, 2)

    with pytest.raises(ValueError, match="Estoque insuficiente"):
        db.dar_baixa_estoque(prod_id, 5)

    # Garante que o registro no SQLite não foi corrompido
    produto = db.buscar_por_id(prod_id)
    assert produto["estoque"] == 2


def test_integridade_nome_unico_sqlite(db):
    """Valida a restrição UNIQUE diretamente no motor SQLite."""
    db.adicionar_produto("Headset USB", 180.00, 4)

    with pytest.raises(sqlite3.IntegrityError):
        db.adicionar_produto("Headset USB", 190.00, 2)
