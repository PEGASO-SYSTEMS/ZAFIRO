import matplotlib.pyplot as plt


def generar_grafica(datos):

    numeros = list(datos.keys())
    valores = list(datos.values())

    plt.bar(numeros, valores)
    plt.title('Distribución Predictiva')
    plt.xlabel('Número')
    plt.ylabel('Probabilidad')

    plt.savefig('static/img/chart.png')