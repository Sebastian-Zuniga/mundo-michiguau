def crear_resultado(caso, nombre, esperado):
    return {
        "caso": caso,
        "nombre": nombre,
        "estado": "FAIL",
        "esperado": esperado,
        "obtenido": "",
        "captura": ""
    }