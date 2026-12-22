from services.posiciones import familia_posicion

CAMPOS = (
    "minutos", "tiros_totales", "tiros_puerta", "pases_totales", "pases_completados", 
    "pases_interceptados", "perdidas", "recuperaciones", "regates_intentados", "regates_exitosos",
    "goles", "asistencias"
)
CAMPOS_PORTERO =(
    "minutos", "paradas", "goles_encajados", "pases_totales", "pases_completados"
)
TOPES_PORTEROS={"paradas": 4, "participacion": 90}
TOPES_POR_FAMILIA = {
    "defensa": {"defensa": 14, "participacion": 90, "eficacia": 0.2},
    "medio": {"defensa": 10, "participacion": 80, "eficacia": 0.5} ,
    "delantero": {"defensa": 5, "participacion": 75, "eficacia": 1.2}
}

def dividir_seguro(a, b):
    if b == 0:
        return 0
    c = a/b
    return c

def escalar(valor, tope):
    return dividir_seguro(min(valor, tope)* 100, tope)
    
def calcular_totales(filas, campos):
    totales = {campo: 0 for campo in campos}
    for dic in filas:
        for campo in campos:
            if campo in dic:  
                totales[campo] += dic[campo]
    return totales

def calcular_porcentajes(totales):
    pase = dividir_seguro(totales["pases_completados"] * 100, totales["pases_totales"]) 
    regate = dividir_seguro(totales["regates_exitosos"] * 100, totales["regates_intentados"])
    tiro = dividir_seguro(totales["tiros_puerta"] * 100, totales["tiros_totales"]) 
    return {"pase": round(pase,2), "regate": round(regate,2), "tiro": round(tiro,2)}

def calcular_porcentajes_porteros(totales):
    pase = dividir_seguro(totales["pases_completados"] * 100, totales["pases_totales"]) 
    seguridad = dividir_seguro(totales["paradas"] * 100, (totales["paradas"] + totales["goles_encajados"]))
    return {"pase": round(pase,2), "seguridad": round(seguridad,2)}

def calcular_radar(totales, porcentajes, partidos, posicion):
    familia_pos = familia_posicion(posicion)
    topes = TOPES_POR_FAMILIA.get(familia_pos.strip().lower(), TOPES_POR_FAMILIA["medio"])
    radar = dict(porcentajes)
    defensa = dividir_seguro((totales["recuperaciones"] + totales["pases_interceptados"]) * 90, totales["minutos"])
    participacion = dividir_seguro(totales["minutos"], partidos)
    eficacia = dividir_seguro((totales["goles"] + totales["asistencias"]) * 90, totales["minutos"])
    radar["defensa"] = round(escalar(defensa, topes["defensa"]), 1)
    radar["participacion"] = round(escalar(participacion, topes["participacion"]), 1)
    radar["eficacia"] = round(escalar(eficacia, topes["eficacia"]), 1)
    return radar

def calcular_radar_porteros(totales, porcentajes, partidos, partidos_cero):
    radar = dict(porcentajes)
    paradas = dividir_seguro(totales["paradas"] * 90, totales["minutos"])
    participacion = dividir_seguro(totales["minutos"], partidos)
    radar["paradas"] = round(escalar(paradas, TOPES_PORTEROS["paradas"]), 1)
    radar["participacion"] = round(escalar(participacion, TOPES_PORTEROS["participacion"]), 1)
    radar["porteria_cero"] = round(dividir_seguro(partidos_cero * 100, partidos), 1)
    return radar

def calcular_perfil(filas, posicion):
    partidos = len(filas)
    totales = calcular_totales(filas, CAMPOS)
    porcentajes = calcular_porcentajes(totales)
    radar = calcular_radar(totales, porcentajes, partidos, posicion)
    dict_perfil = {
        "partidos_jugados": partidos,
        "totales": totales,
        "radar": radar
    }
    return dict_perfil

def calcular_perfil_porteros(filas):
    partidos = len(filas)
    partidos_cero = 0
    for fila in filas:
        if fila["goles_encajados"] == 0:
            partidos_cero += 1
    totales = calcular_totales(filas, CAMPOS_PORTERO)
    porcentajes = calcular_porcentajes_porteros(totales)
    radar = calcular_radar_porteros(totales, porcentajes, partidos, partidos_cero)
    dict_perfil = {
        "partidos_jugados": partidos,
        "totales": totales,
        "radar": radar
    }
    return dict_perfil