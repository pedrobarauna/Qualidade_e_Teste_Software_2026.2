from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_contrato_health_check():
    resposta = client.get("/health")
    assert resposta.status_code == 200
    assert resposta.json() == {"status": "ok", "servico": "iteam-modulo10"}


def test_contrato_listar_produtos():
    resposta = client.get("/produtos")
    assert resposta.status_code == 200
    dados = resposta.json()
    assert isinstance(dados, list)
    assert len(dados) >= 1
    assert {"id", "nome", "preco"}.issubset(dados[0].keys())


def test_contrato_criar_produto_valido():
    payload = {"nome": "Apostila QA", "preco": 59.90}
    resposta = client.post("/produtos", json=payload)

    assert resposta.status_code == 201
    corpo = resposta.json()
    assert corpo["nome"] == "Apostila QA"
    assert corpo["preco"] == 59.90
    assert "id" in corpo


def test_contrato_criar_produto_invalido_retorna_422():
    payload = {"nome": "A", "preco": -10}
    resposta = client.post("/produtos", json=payload)
    assert resposta.status_code == 422


def test_contrato_produto_inexistente_retorna_404():
    resposta = client.get("/produtos/99999")
    assert resposta.status_code == 404
