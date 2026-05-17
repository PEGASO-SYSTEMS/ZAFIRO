from collections import defaultdict


def calcular_markov(numeros, ultimo_numero):

    transiciones = defaultdict(list)

    for i in range(len(numeros) - 1):
        actual = numeros[i]
        siguiente = numeros[i + 1]
        transiciones[actual].append(siguiente)

    posibles = transiciones.get(ultimo_numero, [])

    score = {}

    for numero in posibles:
        score[numero] = score.get(numero, 0) + 1

    return score