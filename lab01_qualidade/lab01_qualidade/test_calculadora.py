from calculadora import somar, eh_maior_de_idade, dividir


def test_somar_dois_numeros():
    resultado = somar(2, 3)
    assert resultado == 5


def test_maior_de_idade():
    assert eh_maior_de_idade(18) is True
    assert eh_maior_de_idade(15) is False


def test_dividir_dois_numeros():
    resultado = dividir(10, 2)
    assert resultado == 5