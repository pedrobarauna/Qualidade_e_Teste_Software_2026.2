# 🧪 Lab 03 — Testes de Unidade (AAA) e Isolamento com Mocks

**Aula 03 (01/12/2026)** | **Foco:** `pytest`, Padrão AAA, `pytest.raises` e `unittest.mock.MagicMock`

---

## 🎯 Missão da Noite

1. Executar os testes existentes e entender a estrutura **Arrange / Act / Assert (AAA)** em `test_unidade_mocks.py`.
   ```bash
   pytest lab03_unidade_mocks/
   ```
2. **Desafio 1 (Unidade):** Adicione um teste para garantir que um cupom inválido (ex: `"DESCONTO99"`) não aplica desconto nenhum, e outro teste garantindo que cupom com espaços e letras minúsculas (`"  iteam10  "`) funciona corretamente.
3. **Desafio 2 (Mock):** Adicione um teste garantindo que, se o valor do pedido for `0` ou negativo em `ServicoPagamento.processar_pedido`, uma exceção `ValueError` é lançada e `gateway_mock.cobrar.assert_not_called()` é verdadeiro!
4. Verifique a cobertura de testes da pasta:
   ```bash
   pytest lab03_unidade_mocks/ --cov=lab03_unidade_mocks --cov-report=term-missing
   ```

---

## 📝 Exercícios de Fixação (Padrão AAA, Exceções e Mocks)

Quer praticar mais antes (ou depois) dos desafios acima? Abra o arquivo **[`exercicios_fixacao_codigo.md`](./exercicios_fixacao_codigo.md)** nesta mesma pasta e faça os **3 exercícios progressivos** sobre **AAA**, **`pytest.raises`** e **`MagicMock` (`return_value` / `side_effect`)**!
