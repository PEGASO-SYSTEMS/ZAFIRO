import sqlite3


def inicializar_db():

    conexion = sqlite3.connect('database.db')

    cursor = conexion.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS historial (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        numeros TEXT,
        resultado TEXT
    )
    ''')

    conexion.commit()
    conexion.close()