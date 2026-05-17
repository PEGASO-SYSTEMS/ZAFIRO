def calcular_calor(numero, calientes, frios):

    score = 1

    if numero in calientes:
        score *= 2.5

    if numero in frios:
        score *= 0.5

    return score