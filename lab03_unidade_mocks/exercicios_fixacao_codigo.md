# 📝 Exercícios de Fixação — Testes de Unidade (AAA), Exceções e Mocks (`pytest`)

Antes (ou depois) de resolver os desafios de `calculadora_desconto.py` e `servico_pagamento.py`, faça estes **3 exercícios progressivos** para fixar os conceitos da **Aula 03**:
- **Padrão AAA:** organizar cada teste em **Arrange** (preparar), **Act** (executar) e **Assert** (verificar).
- **Testando Exceções:** usar `with pytest.raises(ValueError):` para garantir que erros esperados sejam disparados.
- **Isolamento com Mocks (`unittest.mock.MagicMock`):** simular serviços externos usando `return_value`, `side_effect`, `assert_called_once_with` e `assert_not_called`.

> 💡 **Lembrete da Regra de Ouro do `pytest`:**
> - Todo arquivo de teste começa com **`test_`** (ex: `test_ex01_conta.py`).
> - Toda função de teste começa com **`test_`** (ex: `def test_saque_valido_aaa():`).
> - Nunca acesse a internet de verdade em um teste de unidade — substitua a dependência externa por um **`MagicMock()`**!

---

## 🟢 Exercício 1 — Padrão AAA e `pytest.raises`: Saque Bancário

**Objetivo:** Praticar testes de unidade organizados no padrão **Arrange / Act / Assert** e validar exceções com `pytest.raises`.

1. Dentro de `lab03_unidade_mocks/`, crie o arquivo **`ex01_conta.py`** com a função `sacar(saldo: float, valor: float) -> float` seguindo as regras:
   - Se `valor <= 0` → lança `ValueError("Valor do saque deve ser positivo.")`
   - Se `valor > saldo` → lança `ValueError("Saldo insuficiente.")`
   - Caso contrário → retorna `round(saldo - valor, 2)`

2. Crie o arquivo **`test_ex01_conta.py`** escrevendo os testes abaixo com os comentários `# Arrange`, `# Act` e `# Assert`:
   - Saque válido: saldo `500.00`, saque `120.50` → retorna `379.50`.
   - Saque total (fronteira): saldo `100.00`, saque `100.00` → retorna `0.0`.
   - Saque com valor `0` ou negativo → lança `ValueError` (verifique com `pytest.raises(ValueError, match="positivo")`).
   - Saque maior que o saldo → lança `ValueError` (verifique com `pytest.raises(ValueError, match="insuficiente")`).

   > 💡 **Dica de estrutura AAA com exceção:**
   > ```python
   > import pytest
   > from ex01_conta import sacar
   >
   > def test_saque_maior_que_saldo_lanca_erro():
   >     # Arrange
   >     saldo = 100.00
   >     valor_saque = 150.00
   >
   >     # Act & Assert
   >     with pytest.raises(ValueError, match="insuficiente"):
   >         sacar(saldo, valor_saque)
   > ```

3. Rode no terminal:
   ```bash
   pytest lab03_unidade_mocks/test_ex01_conta.py -v
   ```

---

## 🟡 Exercício 2 — Isolamento com `MagicMock` (`return_value` e chamadas): Notificador de Pedido

**Objetivo:** Criar um dublê de teste (`MagicMock`) para um serviço de e-mail externo e verificar se ele foi chamado corretamente (ou não chamado em caso de erro).

1. Dentro de `lab03_unidade_mocks/`, crie o arquivo **`ex02_notificacao.py`** com a classe abaixo:
   ```python
   class NotificadorPedido:
       def __init__(self, cliente_email):
           self.cliente_email = cliente_email

       def enviar_confirmacao(self, destinatario: str, pedido_id: int) -> bool:
           if not destinatario or "@" not in destinatario:
               raise ValueError("E-mail inválido.")

           status = self.cliente_email.enviar(
               destinatario=destinatario,
               mensagem=f"Pedido #{pedido_id} confirmado!",
           )
           return status == "ENVIADO"
   ```

2. Crie o arquivo **`test_ex02_notificacao.py`** usando `from unittest.mock import MagicMock` para testar:
   - **Envio com sucesso:** configure `email_mock.enviar.return_value = "ENVIADO"`, chame `enviar_confirmacao("aluno@iteam.edu.br", 42)` e verifique:
     - O retorno é `True`.
     - `email_mock.enviar.assert_called_once_with(destinatario="aluno@iteam.edu.br", mensagem="Pedido #42 confirmado!")`.
   - **Envio recusado:** configure `email_mock.enviar.return_value = "FALHA"` e verifique que o retorno é `False`.
   - **E-mail inválido (ex: `"sem-arroba"`):** verifique com `pytest.raises(ValueError)` e garanta que `email_mock.enviar.assert_not_called()` passa!

3. Rode no terminal:
   ```bash
   pytest lab03_unidade_mocks/test_ex02_notificacao.py -v
   ```

---

## 🟠 Exercício 3 — Simulando Falhas de Rede com `side_effect`: Conversor de Moeda

**Objetivo:** Usar `side_effect` em um `MagicMock` para simular queda de uma API externa (ex: `ConnectionError` ou `TimeoutError`) sem depender de internet.

1. Dentro de `lab03_unidade_mocks/`, crie o arquivo **`ex03_cambio.py`** com a classe abaixo:
   ```python
   class ConversorMoeda:
       def __init__(self, api_cambio):
           self.api_cambio = api_cambio

       def converter_para_dolar(self, valor_brl: float) -> float | None:
           if valor_brl <= 0:
               raise ValueError("Valor deve ser positivo.")

           try:
               cotacao = self.api_cambio.obter_cotacao("USD")
           except Exception:
               return None

           return round(valor_brl / cotacao, 2)
   ```

2. Crie o arquivo **`test_ex03_cambio.py`** com 3 testes usando `MagicMock`:
   - **Conversão normal:** `api_mock.obter_cotacao.return_value = 5.0` → converter `100.0` deve retornar `20.0`, e `api_mock.obter_cotacao.assert_called_once_with("USD")`.
   - **Falha de rede (`side_effect`):** `api_mock.obter_cotacao.side_effect = ConnectionError("API fora do ar")` → converter `100.0` deve retornar `None` (sem quebrar o programa!).
   - **Valor inválido (`0.0`):** deve lançar `ValueError` e `api_mock.obter_cotacao.assert_not_called()`.

3. Rode no terminal com relatório de cobertura:
   ```bash
   pytest lab03_unidade_mocks/test_ex03_cambio.py --cov=lab03_unidade_mocks --cov-report=term-missing
   ```

---

## 🚀 Rodando Todos os Exercícios de Uma Vez

Depois de finalizar os 3 exercícios, rode todos juntos com um único comando:

```bash
pytest lab03_unidade_mocks/test_ex*.py -v
```

Quando todos os testes aparecerem **verdes (`PASSED`)**, volte ao `README.md` e complete os **Desafios 1 e 2** em `test_unidade_mocks.py`!
