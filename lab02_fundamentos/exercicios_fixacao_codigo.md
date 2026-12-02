# 📝 Exercícios de Fixação — Fundamentos, Valor Limite e Cobertura (`pytest`)

Antes (ou depois) de resolver a missão do `validador_pix.py`, faça estes **3 exercícios progressivos** para fixar os conceitos da **Aula 02**:
- **Caixa Preta:** Análise de Valor Limite (AVL) e Particionamento de Equivalência.
- **Testes Parametrizados:** `@pytest.mark.parametrize`.
- **Caixa Branca:** Cobertura de código (`--cov`), Código Morto e diferença entre **Erro, Defeito e Falha**.

> 💡 **Lembrete da Regra de Ouro do `pytest`:**
> - Todo arquivo de teste começa com **`test_`** (ex: `test_ex01_avl_ingresso.py`).
> - Toda função de teste começa com **`test_`** (ex: `def test_fronteiras_ingresso():`).
> - Use **`assert`** para validar o comportamento esperado.

---

## 🟢 Exercício 1 — Análise de Valor Limite (AVL): Classificação de Ingresso

**Objetivo:** Praticar **Análise de Valor Limite** e conhecer o decorador `@pytest.mark.parametrize` para testar várias fronteiras sem repetir código.

1. Dentro de `lab02_fundamentos/`, crie o arquivo **`ex01_avl_ingresso.py`** com a função `classificar_ingresso(idade: int) -> str` seguindo as regras:
   - `idade < 0` → retorna `"Inválido"`
   - `0 <= idade <= 12` → retorna `"Infantil"`
   - `13 <= idade <= 59` → retorna `"Inteira"`
   - `idade >= 60` → retorna `"Meia (Idoso)"`

2. Crie o arquivo **`test_ex01_avl_ingresso.py`** usando `@pytest.mark.parametrize` para testar exatamente os **valores de fronteira**:
   - `-1` → `"Inválido"`
   - `0` → `"Infantil"`
   - `12` → `"Infantil"`
   - `13` → `"Inteira"`
   - `59` → `"Inteira"`
   - `60` → `"Meia (Idoso)"`

   > 💡 **Dica de estrutura com `parametrize`:**
   > ```python
   > import pytest
   > from ex01_avl_ingresso import classificar_ingresso
   >
   > @pytest.mark.parametrize("idade, esperado", [
   >     (-1, "Inválido"),
   >     (0, "Infantil"),
   >     # complete as demais fronteiras...
   > ])
   > def test_fronteiras_ingresso(idade, esperado):
   >     assert classificar_ingresso(idade) == esperado
   > ```

3. Rode no terminal:
   ```bash
   pytest lab02_fundamentos/test_ex01_avl_ingresso.py -v
   ```

---

## 🟡 Exercício 2 — Particionamento de Equivalência: Validador de Senha

**Objetivo:** Aplicar **Particionamento de Equivalência** (classes válidas e inválidas) combinado com limites de tamanho.

1. Dentro de `lab02_fundamentos/`, crie o arquivo **`ex02_senha.py`** com a função `validar_senha(senha: str) -> tuple[bool, str]` seguindo as regras:
   - Se a senha for vazia ou só espaços (`not senha or not senha.strip()`) → retorna `(False, "Senha vazia.")`
   - Se o tamanho for menor que **6** ou maior que **20** caracteres → retorna `(False, "Senha deve ter entre 6 e 20 caracteres.")`
   - Se não contiver pelo menos **1 dígito numérico** (dica: `any(c.isdigit() for c in senha)`) → retorna `(False, "Senha deve conter pelo menos um número.")`
   - Caso passe em todas as regras → retorna `(True, "Senha válida.")`

2. Crie o arquivo **`test_ex02_senha.py`** cobrindo cada **classe de equivalência** e **fronteira**:
   - Senha vazia ou só espaços (`"   "`) → `False`
   - Abaixo do mínimo (`"abc12"`, 5 caracteres) → `False`
   - Exatamente no mínimo (`"abcd12"`, 6 caracteres) → `True`
   - Exatamente no máximo (`"a" * 19 + "1"`, 20 caracteres) → `True`
   - Acima do máximo (`"a" * 20 + "1"`, 21 caracteres) → `False`
   - Tamanho válido, mas sem número (`"senhaforte"`) → `False`

3. Rode no terminal:
   ```bash
   pytest lab02_fundamentos/test_ex02_senha.py -v
   ```

---

## 🟠 Exercício 3 — Caixa Branca, Cobertura e Código Morto: Cálculo de Frete

**Objetivo:** Identificar **Erro, Defeito e Falha**, descobrir **Código Morto** usando `--cov` e corrigir um bug de fronteira.

> **Regra de Negócio Oficial:**
> - Compras com valor **menor ou igual a R$ 0,00** são inválidas e devem retornar `-1.0`.
> - Compras a partir de **R$ 200,00 (inclusive)** têm **frete grátis** (`0.0`).
> - Compras abaixo de **R$ 200,00** pagam frete fixo de **R$ 25,00**.

1. Dentro de `lab02_fundamentos/`, crie o arquivo **`ex03_frete.py`** copiando o código abaixo (ele tem **1 defeito de fronteira** e **1 código morto** de propósito!):
   ```python
   def calcular_frete(valor_compra: float) -> float:
       if valor_compra <= 0:
           return -1.0

       if valor_compra > 200.0:
           return 0.0

       return 25.0

       if valor_compra > 1000.0:
           return 0.0
   ```

2. Crie o arquivo **`test_ex03_frete.py`** testando os valores limite:
   - `0.0` → `-1.0`
   - `199.99` → `25.0`
   - `200.00` → `0.0` *(este teste vai falhar inicialmente!)*
   - `250.00` → `0.0`

3. Execute o `pytest` com relatório de cobertura (Caixa Branca):
   ```bash
   pytest lab02_fundamentos/test_ex03_frete.py --cov=lab02_fundamentos --cov-report=term-missing
   ```
   Observe:
   - Qual **Falha** apareceu no terminal?
   - Qual linha foi apontada na coluna `Missing` (**Código Morto**)?
   - Qual foi o **Defeito** no código e qual foi o **Erro humano** de quem programou?

4. Corrija o defeito de fronteira em `ex03_frete.py`, remova o código morto e rode o comando novamente até ver **todos os testes verdes e 100% de cobertura** no arquivo!

---

## 🚀 Rodando Todos os Exercícios de Uma Vez

Depois de finalizar os 3 exercícios, rode todos juntos com um único comando:

```bash
pytest lab02_fundamentos/test_ex*.py -v
```

Quando todos os testes aparecerem **verdes (`PASSED`)**, você estará super afiado para concluir a missão principal do **`validador_pix.py`** no `README.md`!
