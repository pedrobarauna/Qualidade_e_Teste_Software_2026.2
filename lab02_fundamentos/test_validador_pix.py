import pytest
from validador_pix import validar_pix


class TestValidadorPixValorLimite:
    """Suíte baseada em Análise de Valor Limite (AVL) e Particionamento de Equivalência."""

    def test_chave_vazia_deve_falhar(self):
        aprovado, msg = validar_pix("   ", 100.00, 14)
        assert aprovado is False
        assert "Chave" in msg

    @pytest.mark.parametrize(
        "valor, esperado",
        [
            (-0.01, False),    # Abaixo do limite mínimo
            (0.00, False),     # Fronteira inválida (zero)
            (0.01, True),      # Limite mínimo válido
            (4999.99, True),   # Logo abaixo do teto diurno
            (5000.00, True),   # Exatamente no teto diurno (fronteira válida)
            (5000.01, False),  # Logo acima do teto diurno (fronteira inválida)
        ],
    )
    def test_limites_periodo_diurno(self, valor, esperado):
        aprovado, _ = validar_pix("aluno@iteam.edu.br", valor, hora=14)
        assert aprovado is esperado

    @pytest.mark.parametrize(
        "valor, esperado",
        [
            (0.01, True),      # Limite mínimo válido à noite
            (999.99, True),    # Logo abaixo do teto noturno
            (1000.00, True),   # Exatamente no teto noturno (fronteira válida)
            (1000.01, False),  # Logo acima do teto noturno (fronteira inválida)
        ],
    )
    def test_limites_periodo_noturno(self, valor, esperado):
        aprovado, _ = validar_pix("11999998888", valor, hora=22)
        assert aprovado is esperado

    def test_horario_invalido(self):
        aprovado, msg = validar_pix("chave@pix.com", 50.00, hora=25)
        assert aprovado is False
        assert "Horário" in msg
