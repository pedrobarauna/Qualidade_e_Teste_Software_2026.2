"""
Lab 03 — Testes de Unidade com pytest e Padrão AAA (Arrange-Act-Assert)
"""


def calcular_desconto(valor: float, cupom: str | None = None, cliente_vip: bool = False) -> float:
    """
    Calcula o valor final de uma compra aplicando cupons e benefício VIP.

    Regras:
    - Valor não pode ser negativo (lança ValueError).
    - Cupom 'ITEAM10' concede 10% de desconto.
    - Cupom 'BLACK20' concede 20% de desconto.
    - Cliente VIP recebe +5% de desconto cumulativo.
    - O desconto total nunca pode ultrapassar 25% do valor original.
    """
    if valor < 0:
        raise ValueError("O valor da compra não pode ser negativo.")

    percentual = 0.0
    if cupom:
        cupom_normalizado = cupom.strip().upper()
        if cupom_normalizado == "ITEAM10":
            percentual += 0.10
        elif cupom_normalizado == "BLACK20":
            percentual += 0.20

    if cliente_vip:
        percentual += 0.05

    # Teto máximo de desconto: 25%
    percentual = min(percentual, 0.25)

    return round(valor * (1 - percentual), 2)
