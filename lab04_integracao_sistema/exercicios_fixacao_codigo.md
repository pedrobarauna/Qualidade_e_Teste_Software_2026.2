# 📝 Exercícios de Fixação — Integração com SQLite, Fixtures (`tmp_path`), BDD e Regressão

Antes (ou depois) de resolver os desafios de `catalogo_db.py`, faça estes **3 exercícios progressivos** para fixar os conceitos da **Aula 04**:
- **Testes de Integração Real (`sqlite3`):** validar código Python + SQL + constraints (`UNIQUE`, `CHECK`) trabalhando juntos de verdade.
- **Fixtures isoladas (`@pytest.fixture` + `tmp_path` + `yield`):** criar um banco limpo para cada teste e fechá-lo ao final.
- **BDD (`Dado / Quando / Então`):** descrever o comportamento esperado em linguagem clara de negócio.
- **Testes de Regressão:** provar que um bug corrigido nunca mais volta e que falhas não corrompem o banco de dados.

> 💡 **Lembrete da Regra de Ouro do `pytest`:**
> - Todo arquivo de teste começa com **`test_`** (ex: `test_ex01_agenda_db.py`).
> - Use a fixture nativa **`tmp_path`** do `pytest` para que cada teste rode em seu próprio arquivo `.db` temporário — assim um teste nunca interfere no outro!

---

## 🟢 Exercício 1 — Primeira Fixture com `tmp_path` e `UNIQUE`: Agenda de Contatos

**Objetivo:** Praticar integração real com `sqlite3`, criar uma fixture com `yield` e validar uma constraint `UNIQUE` do banco.

1. Dentro de `lab04_integracao_sistema/`, crie o arquivo **`ex01_agenda_db.py`** com o código abaixo:
   ```python
   import sqlite3


   class AgendaDB:
       def __init__(self, db_path: str = ":memory:"):
           self.conn = sqlite3.connect(db_path)
           self.conn.row_factory = sqlite3.Row
           self.conn.execute(
               """
               CREATE TABLE IF NOT EXISTS contatos (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   nome TEXT NOT NULL,
                   email TEXT NOT NULL UNIQUE
               )
               """
           )
           self.conn.commit()

       def adicionar_contato(self, nome: str, email: str) -> int:
           cursor = self.conn.execute(
               "INSERT INTO contatos (nome, email) VALUES (?, ?)",
               (nome, email),
           )
           self.conn.commit()
           return cursor.lastrowid

       def buscar_por_email(self, email: str) -> dict | None:
           row = self.conn.execute(
               "SELECT id, nome, email FROM contatos WHERE email = ?",
               (email,),
           ).fetchone()
           return dict(row) if row else None

       def fechar(self) -> None:
           self.conn.close()
   ```

2. Crie o arquivo **`test_ex01_agenda_db.py`** com uma fixture `agenda(tmp_path)` e **3 testes**:
   - Cadastrar `"Ana Silva"` (`"ana@iteam.edu.br"`) e confirmar que `buscar_por_email` retorna o contato salvo.
   - Buscar um e-mail inexistente (`"naoexiste@iteam.edu.br"`) e confirmar que retorna `None`.
   - Tentar cadastrar dois contatos com o mesmo e-mail e confirmar que o SQLite lança `sqlite3.IntegrityError`.

   > 💡 **Dica de fixture com `tmp_path` e `yield`:**
   > ```python
   > import sqlite3
   > import pytest
   > from ex01_agenda_db import AgendaDB
   >
   > @pytest.fixture
   > def agenda(tmp_path):
   >     db = AgendaDB(str(tmp_path / "agenda.db"))
   >     yield db
   >     db.fechar()
   > ```

3. Rode no terminal:
   ```bash
   pytest lab04_integracao_sistema/test_ex01_agenda_db.py -v
   ```

---

## 🟡 Exercício 2 — Testes de Integração no Estilo BDD: Lista de Tarefas

**Objetivo:** Implementar operações de banco (`INSERT`, `UPDATE`, `SELECT`) e escrever testes documentados em **BDD (Dado / Quando / Então)**.

1. Dentro de `lab04_integracao_sistema/`, crie o arquivo **`ex02_tarefas_db.py`** com uma classe `TarefasDB` contendo:
   - Tabela `tarefas (id INTEGER PRIMARY KEY AUTOINCREMENT, titulo TEXT NOT NULL, concluida INTEGER NOT NULL DEFAULT 0)`.
   - `criar_tarefa(titulo: str) -> int`: insere a tarefa com `concluida = 0` e retorna o `id`.
   - `concluir_tarefa(tarefa_id: int) -> None`: atualiza `concluida = 1` para o `id` informado. Se nenhuma linha for afetada (`cursor.rowcount == 0`), lança `LookupError("Tarefa não encontrada.")`.
   - `listar_pendentes() -> list[dict]`: retorna apenas as tarefas com `concluida = 0`.
   - `fechar() -> None`: fecha a conexão.

2. Crie o arquivo **`test_ex02_tarefas_db.py`** com uma fixture `tarefas_db(tmp_path)` e **3 cenários BDD** (cada teste com docstring `Dado / Quando / Então`):
   - **Cenário 1:** Dado o banco vazio, quando crio `"Estudar pytest"`, então ela aparece em `listar_pendentes()`.
   - **Cenário 2:** Dado que existe a tarefa `"Revisar SQL"`, quando concluo essa tarefa, então `listar_pendentes()` não a inclui mais.
   - **Cenário 3:** Dado que não existe tarefa com ID `999`, quando tento concluir o ID `999`, então deve lançar `LookupError`.

3. Rode no terminal:
   ```bash
   pytest lab04_integracao_sistema/test_ex02_tarefas_db.py -v
   ```

---

## 🟠 Exercício 3 — Teste de Regressão e Integridade: Transferência Bancária

**Objetivo:** Escrever um **Teste de Regressão** provando que uma operação inválida não corrompe os dados persistidos no SQLite.

1. Dentro de `lab04_integracao_sistema/`, crie o arquivo **`ex03_banco_db.py`** com o código abaixo:
   ```python
   import sqlite3


   class BancoDB:
       def __init__(self, db_path: str = ":memory:"):
           self.conn = sqlite3.connect(db_path)
           self.conn.row_factory = sqlite3.Row
           self.conn.execute(
               """
               CREATE TABLE IF NOT EXISTS contas (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   titular TEXT NOT NULL,
                   saldo REAL NOT NULL CHECK(saldo >= 0)
               )
               """
           )
           self.conn.commit()

       def criar_conta(self, titular: str, saldo_inicial: float) -> int:
           if saldo_inicial < 0:
               raise ValueError("Saldo inicial não pode ser negativo.")
           cursor = self.conn.execute(
               "INSERT INTO contas (titular, saldo) VALUES (?, ?)",
               (titular, saldo_inicial),
           )
           self.conn.commit()
           return cursor.lastrowid

       def consultar_saldo(self, conta_id: int) -> float:
           row = self.conn.execute(
               "SELECT saldo FROM contas WHERE id = ?", (conta_id,)
           ).fetchone()
           if not row:
               raise LookupError("Conta não encontrada.")
           return row["saldo"]

       def transferir(self, origem_id: int, destino_id: int, valor: float) -> None:
           if valor <= 0:
               raise ValueError("Valor da transferência deve ser positivo.")

           saldo_origem = self.consultar_saldo(origem_id)
           saldo_destino = self.consultar_saldo(destino_id)

           if valor > saldo_origem:
               raise ValueError("Saldo insuficiente para transferência.")

           self.conn.execute(
               "UPDATE contas SET saldo = ? WHERE id = ?",
               (round(saldo_origem - valor, 2), origem_id),
           )
           self.conn.execute(
               "UPDATE contas SET saldo = ? WHERE id = ?",
               (round(saldo_destino + valor, 2), destino_id),
           )
           self.conn.commit()

       def fechar(self) -> None:
           self.conn.close()
   ```

2. Crie o arquivo **`test_ex03_banco_db.py`** com uma fixture `banco(tmp_path)` e **3 testes**:
   - **Transferência válida (BDD):** Maria (`R$ 500,00`) transfere `R$ 150,00` para João (`R$ 100,00`) → saldo final de Maria é `350.0` e de João é `250.0`.
   - **Teste de Regressão (Saldo Insuficiente):** Maria (`R$ 100,00`) tenta transferir `R$ 300,00` para João (`R$ 50,00`) → lança `ValueError` **e os dois saldos continuam intactos no SQLite (`100.0` e `50.0`)**!
   - **Conta inexistente:** tentar transferir para um `destino_id` inexistente (`999`) lança `LookupError` e mantém o saldo da origem intacto.

3. Rode no terminal:
   ```bash
   pytest lab04_integracao_sistema/test_ex03_banco_db.py -v
   ```

---

## 🚀 Rodando Todos os Exercícios de Uma Vez

Depois de finalizar os 3 exercícios, rode todos juntos com um único comando:

```bash
pytest lab04_integracao_sistema/test_ex*.py -v
```

Quando todos os testes aparecerem **verdes (`PASSED`)**, volte ao `README.md` e complete os **Desafios 1 e 2** em `catalogo_db.py` e `test_catalogo_db.py`!
