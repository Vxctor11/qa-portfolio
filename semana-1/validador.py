def es_email_valido(email):
    # Reglas:
    # 1. Debe tener exactamente un "@"
    if email.count("@") !=1:
        return False
    # 2. Debe tener un "." después del "@"
    dominio = email.split("@")[1]
    
    if "." not in dominio:
        return False
    # 3. No puede empezar ni terminar con "@"
    if email.startswith("@") or email.endswith("@"):
         return False

    if dominio.startswith(".") or dominio.endswith("."):
        return False

    if " " in email:
        return False
    return True
    
   


if __name__ == "__main__":
    print(es_email_valido("victor@claro.com"))  # debería ser True
    print(es_email_valido("victor@@claro.com"))  # debería ser False
    print(es_email_valido("@claro.com"))  # debería ser False
    print(es_email_valido("victor@claro"))  # debería ser False
    print(es_email_valido("victorclaro.com"))  # debería ser False
    print(es_email_valido("victor@.com"))  # ¿qué debería dar?
    print(es_email_valido(""))  # debería ser True
    # Agrega aquí al menos 4 emails inválidos
