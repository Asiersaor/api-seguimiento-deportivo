POSICIONES = [
    {"valor": "portero", "etiqueta": "Portero", "familia": "portero"},
    {"valor": "defensa central", "etiqueta": "Defensa central", "familia": "defensa"},
    {"valor": "lateral derecho", "etiqueta": "Lateral derecho", "familia": "defensa"},
    {"valor": "lateral izquierdo", "etiqueta": "Lateral izquierdo", "familia": "defensa"},
    {"valor": "pivote", "etiqueta": "Pivote", "familia": "medio"},
    {"valor": "mediocentro", "etiqueta": "Mediocentro", "familia": "medio"},
    {"valor": "mediapunta", "etiqueta": "Mediapunta", "familia": "medio"},
    {"valor": "extremo izquierdo", "etiqueta": "Extremo izquierdo", "familia": "delantero"},
    {"valor": "extremo derecho", "etiqueta": "Extremo derecho", "familia": "delantero"},
    {"valor": "delantero centro", "etiqueta": "Delantero centro", "familia": "delantero"}
]

def normalizacion_texto(posicion: str):
    posicion_minuscula = posicion.lower()
    posicion_normalizada = " ".join(posicion_minuscula.split())
    return posicion_normalizada

def existe_posicion(posicion):
    validacion = False
    posicion_normalizada = normalizacion_texto(posicion)
    for p in POSICIONES:
        if p["valor"] == posicion_normalizada:
            validacion = True
            break
    return validacion    
    
def familia_posicion(posicion):
    familia = "medio"
    posicion_normalizada = normalizacion_texto(posicion)
    for p in POSICIONES:
        if p["valor"] == posicion_normalizada:
            familia = p["familia"]
    return familia

