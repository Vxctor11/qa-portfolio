from validador import es_email_valido

def test_email_valido():
    assert es_email_valido("victor@claro.com") == True

def test_dos_arrobas():
    assert es_email_valido("victor@@claro.com") == False

def test_sin_arroba():
    assert es_email_valido("victorclaro.com") == False

def test_empieza_con_arroba():
    assert es_email_valido("@claro.com") == False
    
def test_sin_punto_en_dominio():
    assert es_email_valido("victor@claro") == False

def test_email_vacio():
    assert es_email_valido("") == False
    
def test_punto_pegado_a_arroba():
    assert es_email_valido("victor@.com") == False

def test_termina_en_punto():
    assert es_email_valido("victor@claro.") == False

def test_con_espacio():
    assert es_email_valido("victor @claro.com") == False