import pytest
from validador import es_email_valido

@pytest.mark.parametrize("email, esperado", [
    ("victor@ejemplo.com", True),
    ("victorejemplo.com", False),
    ("victor ejemplo.com", False),
    ("victor@ejemplocom", False),
    ("victorejemplocom", False),
    ("victor@ejemplo.com.", False),
    ("@victor@ejemplo.com", False),
    ("victor@.ejemplo.com", False),
    ("victor@ejemplo .com", False),
    ("victor@ejemplo.c0m", False),
    ("victor@@ejemplo.com", False),
    ("", False),
])
def test_es_email_valido(email, esperado):
    assert es_email_valido(email) == esperado