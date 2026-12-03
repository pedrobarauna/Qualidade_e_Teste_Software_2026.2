"""
Lab 04 — Testes de Integração Real com SQLite, Prevenção de Regressão e BDD
"""

import sqlite3


class CatalogoDB:
    """Repositório de produtos conectado a um banco SQLite real."""

    def __init__(self, db_path: str = ":memory:"):
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self._criar_tabela()

    def _criar_tabela(self) -> None:
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS produtos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL UNIQUE,
                preco REAL NOT NULL CHECK(preco >= 0),
                estoque INTEGER NOT NULL CHECK(estoque >= 0)
            )
            """
        )
        self.conn.commit()

    def adicionar_produto(self, nome: str, preco: float, estoque: int) -> int:
        if preco < 0 or estoque < 0:
            raise ValueError("Preço e estoque não podem ser negativos.")
        cursor = self.conn.execute(
            "INSERT INTO produtos (nome, preco, estoque) VALUES (?, ?, ?)",
            (nome, preco, estoque),
        )
        self.conn.commit()
        return cursor.lastrowid

    def buscar_por_id(self, produto_id: int) -> dict | None:
        row = self.conn.execute(
            "SELECT id, nome, preco, estoque FROM produtos WHERE id = ?",
            (produto_id,),
        ).fetchone()
        return dict(row) if row else None

    def dar_baixa_estoque(self, produto_id: int, quantidade: int) -> dict:
        if quantidade <= 0:
            raise ValueError("Quantidade de baixa deve ser positiva.")

        produto = self.buscar_por_id(produto_id)
        if not produto:
            raise LookupError("Produto não encontrado.")

        novo_estoque = produto["estoque"] - quantidade
        if novo_estoque < 0:
            raise ValueError("Estoque insuficiente para realizar a baixa.")

        self.conn.execute(
            "UPDATE produtos SET estoque = ? WHERE id = ?",
            (novo_estoque, produto_id),
        )
        self.conn.commit()
        return self.buscar_por_id(produto_id)

    def fechar(self) -> None:
        self.conn.close()
