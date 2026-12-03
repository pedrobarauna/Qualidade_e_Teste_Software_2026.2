# 🧪 Lab 04 — Testes de Integração (SQLite), Regressão e BDD

**Aula 04 (02/12/2026)** | **Foco:** Integração real com banco de dados, Fixtures `pytest` (`tmp_path`), Regressão e BDD

---

## 🎯 Missão da Noite

Diferente do Lab 03 (onde mockamos o gateway externo), aqui validamos a **integração real** entre o código Python e o motor de banco de dados `SQLite` (incluindo constraints `UNIQUE` e `CHECK`).

### Passo a Passo
1. Execute os testes de integração:
   ```bash
   pytest lab04_integracao_sistema/
   ```
2. **Desafio 1 (Nova Feature + Integração):** Implemente o método `listar_produtos()` e `remover_produto(produto_id)` em `catalogo_db.py`.
3. **Desafio 2 (BDD):** Escreva testes de integração em `test_catalogo_db.py` documentados com **Dado / Quando / Então** para validar a listagem e a remoção de produtos, incluindo o caso de tentar dar baixa em um `produto_id` inexistente (`LookupError`).

---

## 📝 Exercícios de Fixação (SQLite, Fixtures `tmp_path`, BDD e Regressão)

Quer praticar mais antes (ou depois) dos desafios acima? Abra o arquivo **[`exercicios_fixacao_codigo.md`](./exercicios_fixacao_codigo.md)** nesta mesma pasta e faça os **3 exercícios progressivos** de integração real com SQLite!
