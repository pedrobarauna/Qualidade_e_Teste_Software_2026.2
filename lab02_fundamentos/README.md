# 🧪 Lab 02 — Caça ao Erro/Defeito/Falha, Código Morto e Valor Limite (PIX)

**Aula 02 (30/11/2026)** | **Foco:** Fundamentos de Teste, Caixa Preta (AVL) e Caixa Branca (Cobertura)

---

## 🎯 Missão da Noite

O módulo `validador_pix.py` chegou da equipe de desenvolvimento com reclamações de clientes que **não conseguem fazer PIX de exatamente R$ 5.000,00 de dia ou R$ 1.000,00 à noite**, além de relatos de transações de R$ 0,00 sendo aprovadas!

### Passo a Passo
1. Execute os testes de Análise de Valor Limite:
   ```bash
   pytest lab02_fundamentos/
   ```
2. Verifique a cobertura de código (Caixa Branca) para encontrar linhas nunca executadas (**Código Morto**):
   ```bash
   pytest lab02_fundamentos/ --cov=lab02_fundamentos --cov-report=term-missing
   ```
3. Classifique cada problema encontrado:
   - **Erro (Humano):** O equívoco do programador ao escrever a regra.
   - **Defeito (Bug):** A linha incorreta no código-fonte.
   - **Falha:** O comportamento incorreto observado na execução dos testes.
4. Corrija os 3 defeitos de fronteira em `validador_pix.py` e remova o código morto.
5. Rode novamente o `pytest` com `--cov` e busque **100% de cobertura** com todos os testes verdes!

---

## 📝 Exercícios de Fixação (Caixa Preta, Valor Limite e Cobertura)

Quer praticar ainda mais os conceitos de hoje (**Análise de Valor Limite**, **Particionamento de Equivalência**, **`@pytest.mark.parametrize`** e **Cobertura / Código Morto**)? Abra o arquivo **[`exercicios_fixacao_codigo.md`](./exercicios_fixacao_codigo.md)** nesta mesma pasta e faça os **3 exercícios progressivos**!
