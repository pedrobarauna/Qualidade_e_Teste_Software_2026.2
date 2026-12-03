# 🧪 Lab 05 — Automação de API (FastAPI), UI Headless (Selenium) e CI/CD

**Aula 05 (03/12/2026)** | **Foco:** Contrato de API REST, Testes E2E com Selenium Headless e GitHub Actions

---

## 🎯 Missão da Noite

1. **Suba a aplicação FastAPI** localmente (ou no Codespaces, porta `8000`) para explorar a interface e o Swagger (`/docs`):
   ```bash
   uvicorn lab05_automacao_cicd.app:app --reload --port 8000
   ```
2. **Execute os testes de Contrato de API:**
   ```bash
   pytest lab05_automacao_cicd/test_api.py
   ```
3. **Execute o teste de Interface Web (Selenium Headless):**
   ```bash
   pytest lab05_automacao_cicd/test_ui.py
   ```
4. **Inspecione o Pipeline de CI/CD:** Abra `.github/workflows/ci.yml`, entenda cada etapa e faça um `git push` (ou Pull Request) para ver a aba **Actions** do GitHub validar todos os testes automaticamente!
5. **Desafio Extra:** Adicione um teste em `test_ui.py` validando que, ao clicar em "Confirmar Presença" com o campo vazio, a mensagem `"Por favor, informe seu nome."` é exibida na tela.
