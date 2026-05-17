def convertir_lista(texto):
    return [int(x.strip()) for x in texto.split(',') if x.strip()]