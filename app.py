from flask import Flask, render_template, request
from model.predictor import ejecutar_prediccion
from database.database import inicializar_db

app = Flask(__name__)

inicializar_db()

@app.route('/', methods=['GET', 'POST'])
def index():

    resultado = None
    error = None

    if request.method == 'POST':
        try:
            numeros = request.form['numeros']
            ultimo_numero = int(request.form['ultimo_numero'])
            calientes = request.form['calientes']
            frios = request.form['frios']

            numeros_lista = [int(x.strip()) for x in numeros.split(',') if x.strip()]
            calientes_lista = [int(x.strip()) for x in calientes.split(',') if x.strip()]
            frios_lista = [int(x.strip()) for x in frios.split(',') if x.strip()]

            resultado = ejecutar_prediccion(
                numeros_lista,
                ultimo_numero,
                calientes_lista,
                frios_lista
            )

        except Exception as e:
            error = str(e)

    return render_template(
        'index.html',
        resultado=resultado,
        error=error
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)