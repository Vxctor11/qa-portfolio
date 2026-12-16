import pytest
from telefono import es_telefono_valido

@pytest.mark.parametrize("numero, esperado", [
    ("787-888-7777", True),
    ("7878887777", True),
    ("939-888-7777", True),
    ("9398887777", True),
    ("787-888-12345", False),
    ("787-888-12", False),
    ("555-888-7777", False),
    ("787 888 7777", False),
    ("787.888.7777", False),
    ("787/888/7777", False),
    ("787/888/777a", False),
    ("", False),
])

def test_es_telefono_valido(numero,esperado):
    assert es_telefono_valido(numero) == esperado