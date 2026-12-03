import shutil
import threading
import time
import pytest
import uvicorn
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

from app import app


def _criar_driver_headless():
    """Configura Chrome/Chromium em modo headless compatível com Codespaces e GitHub Actions."""
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1280,720")

    chromium_bin = shutil.which("chromium") or shutil.which("chromium-browser")
    if chromium_bin:
        options.binary_location = chromium_bin

    chromedriver_bin = shutil.which("chromedriver")
    if chromedriver_bin:
        service = Service(executable_path=chromedriver_bin)
        return webdriver.Chrome(service=service, options=options)

    return webdriver.Chrome(options=options)


@pytest.fixture(scope="module")
def servidor_local():
    """Sobe a aplicação FastAPI em segundo plano na porta 8001 para o teste E2E."""
    config = uvicorn.Config(app, host="127.0.0.1", port=8001, log_level="error")
    server = uvicorn.Server(config)
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    time.sleep(0.8)
    yield "http://127.0.0.1:8001"
    server.should_exit = True
    thread.join(timeout=2)


def test_ui_confirmar_presenca_headless(servidor_local):
    """Teste E2E de Interface Web usando Selenium Headless."""
    driver = _criar_driver_headless()
    try:
        driver.get(servidor_local)

        titulo = driver.find_element(By.ID, "titulo").text
        assert "ITEAM Store" in titulo

        campo_nome = driver.find_element(By.ID, "nome-aluno")
        botao = driver.find_element(By.ID, "btn-enviar")

        campo_nome.send_keys("Turma 04")
        botao.click()

        mensagem = driver.find_element(By.ID, "mensagem").text
        assert mensagem == "Bem-vindo(a) ao Lab 05, Turma 04!"
    finally:
        driver.quit()
