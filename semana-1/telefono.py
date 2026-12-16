def es_telefono_valido(numero):

    codigos = ["787", "939"]

    limpio = ""
    for c in numero:
        if c != "-":
            limpio = limpio + c

    if len(limpio) != 10:
        return False
    
    if not limpio.isdigit():
        return False

    if limpio[:3] not in codigos:
        return False
    return True