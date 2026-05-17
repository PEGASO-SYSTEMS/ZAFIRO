from model.statistics_engine import calcular_frecuencia
from model.hotcold_engine import calcular_calor
from model.markov_engine import calcular_markov
from model.scoring_engine import normalizar


def ejecutar_prediccion(
    numeros,
    ultimo_numero,
    calientes,
    frios
):

    frecuencia = calcular_frecuencia(numeros)

    markov = calcular_markov(numeros, ultimo_numero)

    scores = {}

    for numero in range(37):

        score = 1

        score += frecuencia.get(numero, 0) * 1.5

        score += markov.get(numero, 0) * 2

        score *= calcular_calor(numero, calientes, frios)

        scores[numero] = score

    probabilidades = normalizar(scores)

    ranking = sorted(
        probabilidades.items(),
        key=lambda x: x[1],
        reverse=True
         )

    return ranking[:10]