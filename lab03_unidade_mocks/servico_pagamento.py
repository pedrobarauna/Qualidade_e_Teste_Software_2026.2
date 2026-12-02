"""
Lab 03 — Isolamento de Dependências Externas com Mocks (unittest.mock)
"""

import requests


class GatewayPagamento:
    """Cliente HTTP real para um gateway externo de pagamentos."""

    def __init__(self, base_url: str = "https://api.gateway-ficticio.com"):
        self.base_url = base_url

    def cobrar(self, cliente_id: str, valor: float) -> dict:
        resposta = requests.post(
            f"{self.base_url}/cobrancas",
            json={"cliente_id": cliente_id, "valor": valor},
            timeout=5,
        )
        resposta.raise_for_status()
        return resposta.json()


class ServicoPagamento:
    """Regra de negócio que depende de um GatewayPagamento injetado."""

    def __init__(self, gateway: GatewayPagamento):
        self.gateway = gateway

    def processar_pedido(self, cliente_id: str, valor: float) -> dict:
        if valor <= 0:
            raise ValueError("Valor do pedido deve ser positivo.")

        try:
            retorno = self.gateway.cobrar(cliente_id=cliente_id, valor=valor)
        except Exception as erro:
            return {
                "sucesso": False,
                "status": "ERRO_COMUNICACAO",
                "detalhe": str(erro),
            }

        if retorno.get("status") == "APROVADO":
            return {
                "sucesso": True,
                "status": "PAGO",
                "transacao_id": retorno.get("id"),
            }

        return {
            "sucesso": False,
            "status": "RECUSADO",
            "transacao_id": retorno.get("id"),
        }
