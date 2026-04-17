
def generar_cadenas(alfabeto, max_len):
    resultado = [""]

    for i in range(1, max_len + 1):
        nuevas = []
        for cadena in resultado:
            for simbolo in alfabeto:
                nuevas.append(cadena + simbolo)
        resultado += nuevas

    final = []
    for elemento in resultado:
        if elemento not in final:
            final.append(elemento)

    return final


def pertenece(cadena, lenguaje):
    for elemento in lenguaje:
        if elemento == cadena:
            return True
    return False


def union(L1, L2):
    resultado = L1.copy()
    for elemento in L2:
        if elemento not in resultado:
            resultado.append(elemento)
    return resultado


def concatenacion(L1, L2):
    resultado = []
    for x in L1:
        for y in L2:
            resultado.append(x + y)
    return resultado


def kleene_star(L, max_iter):
    resultado = [""]
    actual = [""]

    for i in range(1, max_iter + 1):
        nuevo = []

        for x in actual:
            for y in L:
                nuevo.append(x + y)

        for elemento in nuevo:
            if elemento not in resultado:
                resultado.append(elemento)

        actual = nuevo

    return resultado


def kleene_plus(L, max_iter):
    resultado = []
    actual = L.copy()

    for i in range(1, max_iter + 1):
        nuevo = []

        for x in actual:
            for y in L:
                nuevo.append(x + y)

        for elemento in nuevo:
            if elemento not in resultado:
                resultado.append(elemento)

        actual = nuevo

    return resultado


def analizar_crecimiento(L):
    resultados = []

    for i in range(1, 6):
        res = kleene_star(L, i)
        resultados.append((i, len(res)))

    return resultados