"""
Lab 02 — Caça ao Erro/Defeito/Falha, Código Morto e Análise de Valor Limite (PIX)

Regras de Negócio Oficiais:
1. A chave PIX não pode ser vazia ou conter apenas espaços.
2. O valor deve ser estritamente positivo (mínimo R$ 0,01).
3. No período diurno (06h às 19h), o limite máximo por transação é R$ 5.000,00 (inclusive).
4. No período noturno (20h às 05h), o limite máximo por transação é R$ 1.000,00 (inclusive).

ATENÇÃO: Este arquivo contém DEFEITOS PRÉ-MEDITADOS e CÓDIGO MORTO para auditoria em sala!
"""

LIMITE_DIURNO = 5000.00
LIMITE_NOTURNO = 1000.00


def validar_pix(chave: str, valor: float, hora: int) -> tuple[bool, str]:
    """
    Valida uma transferência PIX e retorna (aprovado, mensagem).
    """
    if not chave or not chave.strip():
        return False, "Chave PIX inválida."

    if hora < 0 or hora > 23:
        return False, "Horário inválido."

    # DEFEITO 1: Aceita valor igual a 0 (deveria ser <= 0)
    if valor < 0:
        return False, "Valor deve ser maior que zero."

    # Período noturno: 20h às 05h59 (horas 20..23 e 0..5)
    eh_noturno = hora >= 20 or hora <= 5

    if eh_noturno:
        # DEFEITO 2 (Valor Limite): Bloqueia exatamente R$ 1.000,00 (usou >= em vez de >)
        if valor >= LIMITE_NOTURNO:
            return False, "Valor excede o limite noturno de R$ 1.000,00."
    else:
        # DEFEITO 3 (Valor Limite): Bloqueia exatamente R$ 5.000,00 (usou >= em vez de >)
        if valor >= LIMITE_DIURNO:
            return False, "Valor excede o limite diurno de R$ 5.000,00."

    return True, "PIX aprovado."

    # CÓDIGO MORTO (Dead Code): nunca será executado porque está após o return!
    if valor > 10000:
        return False, "Alerta de fraude legado."
