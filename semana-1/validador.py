def es_email_valido(email):
    # Reglas:
    # 1. Debe tener exactamente un "@"
    if email.count("@") !=1:
        return False
    # 2. Debe tener un "." después del "@"
    dominio = email.split("@")[1]
    ultima = dominio.split(".")[-1]
    
    if "." not in dominio:
        return False
    # 3. No puede empezar ni terminar con "@"
    if email.startswith("@") or email.endswith("@"):
         return False

    if dominio.startswith(".") or dominio.endswith("."):
        return False

    if " " in email:
        return False

    if not ultima.isalpha():
        return False

    return True
