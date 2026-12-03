"""
Lab 05 — Automação de Contrato de API REST (FastAPI) e Interface Web (Selenium Headless)
"""

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

app = FastAPI(title="ITEAM Store API — Módulo 10")


class ProdutoIn(BaseModel):
    nome: str = Field(..., min_length=2)
    preco: float = Field(..., gt=0)


class ProdutoOut(ProdutoIn):
    id: int


_BANCO_MEMORIA: list[dict] = [
    {"id": 1, "nome": "Curso Full Stack ITEAM", "preco": 499.90},
]


@app.get("/health")
def health_check():
    return {"status": "ok", "servico": "iteam-modulo10"}


@app.get("/produtos", response_model=list[ProdutoOut])
def listar_produtos():
    return _BANCO_MEMORIA


@app.post("/produtos", response_model=ProdutoOut, status_code=201)
def criar_produto(produto: ProdutoIn):
    novo_id = len(_BANCO_MEMORIA) + 1
    registro = {"id": novo_id, "nome": produto.nome, "preco": produto.preco}
    _BANCO_MEMORIA.append(registro)
    return registro


@app.get("/produtos/{produto_id}", response_model=ProdutoOut)
def obter_produto(produto_id: int):
    for item in _BANCO_MEMORIA:
        if item["id"] == produto_id:
            return item
    raise HTTPException(status_code=404, detail="Produto não encontrado")


@app.get("/", response_class=HTMLResponse)
def pagina_inicial():
    return """
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
        <meta charset="UTF-8">
        <title>ITEAM - Laboratório de Qualidade</title>
    </head>
    <body>
        <h1 id="titulo">ITEAM Store — Portal de Testes E2E</h1>
        <form id="form-saudacao" onsubmit="event.preventDefault(); saudar();">
            <label for="nome-aluno">Nome do Aluno:</label>
            <input id="nome-aluno" type="text" placeholder="Digite seu nome" />
            <button id="btn-enviar" type="submit">Confirmar Presença</button>
        </form>
        <p id="mensagem"></p>

        <script>
            function saudar() {
                const nome = document.getElementById("nome-aluno").value.trim();
                const msg = document.getElementById("mensagem");
                if (!nome) {
                    msg.textContent = "Por favor, informe seu nome.";
                    return;
                }
                msg.textContent = `Bem-vindo(a) ao Lab 05, ${nome}!`;
            }
        </script>
    </body>
    </html>
    """
