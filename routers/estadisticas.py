# Imports de librerias.

from fastapi import APIRouter, HTTPException
from database import conexion
from psycopg.errors import UniqueViolation
from schemas.estadistica import EstadisticasEntrada, EstadisticasSalidas, EstadisticasPorterosEntrada, EstadisticasPorterosSalidas

# Declaracion de router.

router = APIRouter(prefix= "/partidos", tags=["Estadisticas por partido"])

# Consultas SQL para los endpoints.

consulta_añadir_estadisticas = """
INSERT INTO estadisticas (
    jugador_id, partido_id, minutos, tiros_totales, tiros_puerta,
    pases_totales, pases_completados, pases_interceptados, perdidas,
    recuperaciones, regates_intentados, regates_exitosos, goles, asistencias
) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
RETURNING id;
"""
consulta_jugador_id = "SELECT * FROM jugadores WHERE id = %s;"
consulta_partido_id = "SELECT * FROM partidos WHERE id = %s;"
consulta_modificar_estadisticas = """
UPDATE estadisticas SET
    minutos = %s,
    tiros_totales = %s,
    tiros_puerta = %s,
    pases_totales = %s,
    pases_completados = %s,
    pases_interceptados = %s,
    perdidas = %s,
    recuperaciones = %s,
    regates_intentados = %s,
    regates_exitosos = %s,
    goles = %s,
    asistencias = %s
WHERE jugador_id = %s AND partido_id = %s;
"""
consulta_estadistica = "SELECT id FROM estadisticas WHERE jugador_id = %s AND partido_id = %s;"
consulta_eliminar_estadisticas = "DELETE FROM estadisticas WHERE jugador_id = %s AND partido_id = %s;"
consulta_añadir_estadisticas_porteros = """
INSERT INTO estadisticas_porteros (
    jugador_id, partido_id, minutos, paradas, goles_encajados,
    pases_totales, pases_completados
) VALUES (%s, %s, %s, %s, %s, %s, %s)
RETURNING id;
"""
consulta_modificar_estadisticas_porteros = """
UPDATE estadisticas_porteros SET
    minutos = %s,
    paradas = %s,
    goles_encajados = %s,
    pases_totales = %s,
    pases_completados = %s
WHERE jugador_id = %s AND partido_id = %s;
"""
consulta_estadisticas_porteros = "SELECT id FROM estadisticas_porteros WHERE jugador_id = %s AND partido_id = %s;"
consulta_eliminar_estadistica_porteros = "DELETE FROM estadisticas_porteros WHERE jugador_id = %s AND partido_id = %s;"

# Endpoint para añadir estadisticas.

@router.post("/{partido_id}/{jugador_id}/estadisticas", response_model=EstadisticasSalidas)
def añadir_estadisticas(partido_id: int, jugador_id: int, datos: EstadisticasEntrada):
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consulta_jugador_id, (jugador_id,))
        if cur.fetchone() is None:
            raise HTTPException(status_code=404, detail="No se ha encontrado el jugador.")
        cur.execute(consulta_partido_id, (partido_id,))
        if cur.fetchone() is None:
            raise HTTPException(status_code=404, detail="No se ha encontrado el partido.")
        try:
            cur.execute(consulta_añadir_estadisticas, 
                    (
                        jugador_id , partido_id, datos.minutos, 
                        datos.tiros_totales, datos.tiros_puerta, datos.pases_totales, 
                        datos.pases_completados, datos.pases_interceptados, datos.perdidas, 
                        datos.recuperaciones, datos.regates_intentados, datos.regates_exitosos,
                        datos.goles, datos.asistencias
                    ))
        except UniqueViolation:
            raise HTTPException(status_code=409, detail="Ya existe estadística de este jugador en este partido")
        id = cur.fetchone()["id"]
        estadisticas_salida = EstadisticasSalidas(
                        minutos=datos.minutos, tiros_totales=datos.tiros_totales,
                        tiros_puerta=datos.tiros_puerta, pases_totales=datos.pases_totales, pases_completados=datos.pases_completados,
                        pases_interceptados=datos.pases_interceptados, perdidas=datos.perdidas, recuperaciones=datos.recuperaciones,
                        regates_intentados=datos.regates_intentados, regates_exitosos=datos.regates_exitosos, goles=datos.goles,
                        asistencias=datos.asistencias, id=id, jugador_id=jugador_id, partido_id= partido_id
                                                )
        con.commit()
    finally:
        con.close()
    return estadisticas_salida

@router.put("/{partido_id}/{jugador_id}/estadisticas", response_model=EstadisticasSalidas)
def editar_estadisticas(partido_id: int, jugador_id: int, datos: EstadisticasEntrada):
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consulta_jugador_id, (jugador_id,))
        if cur.fetchone() is None:
            raise HTTPException(status_code=404, detail="No se ha encontrado el jugador.")
        cur.execute(consulta_partido_id, (partido_id,))
        if cur.fetchone() is None:
            raise HTTPException(status_code=404, detail="No se ha encontrado el partido.")
        cur.execute(consulta_estadistica, (jugador_id, partido_id)) 
        fila = cur.fetchone()
        if fila is None:
            raise HTTPException(status_code=404, detail="No hay estadísticas de este jugador en este partido.")
        id_estadisticas = fila["id"]
        cur.execute(consulta_modificar_estadisticas, 
                        (
                        datos.minutos, datos.tiros_totales, datos.tiros_puerta,
                        datos.pases_totales, datos.pases_completados, datos.pases_interceptados,
                        datos.perdidas, datos.recuperaciones, datos.regates_intentados,
                        datos.regates_exitosos, datos.goles, datos.asistencias,
                        jugador_id, partido_id,
                            ))
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail= "No hay estadisticas de este jugador en este partido.")
        estadisticas_salida = EstadisticasSalidas(
                        minutos=datos.minutos, tiros_totales=datos.tiros_totales,
                        tiros_puerta=datos.tiros_puerta, pases_totales=datos.pases_totales, pases_completados=datos.pases_completados,
                        pases_interceptados=datos.pases_interceptados, perdidas=datos.perdidas, recuperaciones=datos.recuperaciones,
                        regates_intentados=datos.regates_intentados, regates_exitosos=datos.regates_exitosos, goles=datos.goles,
                        asistencias=datos.asistencias, id=id_estadisticas, jugador_id=jugador_id, partido_id= partido_id
                                                )
        con.commit()
    finally:
        con.close()
    return estadisticas_salida

# Endpoint para eliminar las estadisticas de un jugador en un partido.

@router.delete("/{partido_id}/{jugador_id}/estadisticas", status_code=204)
def eliminar_estadisticas(partido_id: int, jugador_id: int):
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consulta_eliminar_estadisticas, (jugador_id, partido_id))
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="No hay estadísticas de este jugador en este partido.")
        con.commit()
    finally:
        con.close()

# Endpoint para consultar estadisticas.

@router.post("/{partido_id}/{jugador_id}/estadisticas_porteros", response_model=EstadisticasPorterosSalidas)
def añadir_estadisticas_porteros(partido_id: int, jugador_id: int, datos: EstadisticasPorterosEntrada):
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consulta_jugador_id, (jugador_id,))
        if cur.fetchone() is None:
            raise HTTPException(status_code=404, detail="No se ha encontrado el jugador.")
        cur.execute(consulta_partido_id, (partido_id,))
        if cur.fetchone() is None:
            raise HTTPException(status_code=404, detail="No se ha encontrado el partido.")
        try:
            cur.execute(consulta_añadir_estadisticas_porteros, 
                    (
                        jugador_id , partido_id, datos.minutos, 
                        datos.paradas, datos.goles_encajados, datos.pases_totales, 
                        datos.pases_completados
                    ))
        except UniqueViolation:
            raise HTTPException(status_code=409, detail="Ya existe estadística de este jugador en este partido")
        id = cur.fetchone()["id"]
        estadisticas_porteros_salida = EstadisticasPorterosSalidas(
                        minutos=datos.minutos, paradas=datos.paradas,
                        goles_encajados=datos.goles_encajados, pases_totales=datos.pases_totales,
                        pases_completados=datos.pases_completados, id=id,
                        jugador_id=jugador_id, partido_id= partido_id
                                                )
        con.commit()
    finally:
        con.close()
    return estadisticas_porteros_salida

@router.put("/{partido_id}/{jugador_id}/estadisticas_porteros", response_model=EstadisticasPorterosSalidas)
def editar_estadisticas_porteros(partido_id: int, jugador_id: int, datos: EstadisticasPorterosEntrada):
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consulta_jugador_id, (jugador_id,))
        if cur.fetchone() is None:
            raise HTTPException(status_code=404, detail="No se ha encontrado el jugador.")
        cur.execute(consulta_partido_id, (partido_id,))
        if cur.fetchone() is None:
            raise HTTPException(status_code=404, detail="No se ha encontrado el partido.")
        cur.execute(consulta_estadisticas_porteros, (jugador_id, partido_id)) 
        fila = cur.fetchone()
        if fila is None:
            raise HTTPException(status_code=404, detail="No hay estadísticas de este jugador en este partido.")
        id_estadisticas_porteros = fila["id"]
        cur.execute(consulta_modificar_estadisticas_porteros, 
                        (
                        datos.minutos, 
                        datos.paradas, datos.goles_encajados, datos.pases_totales, 
                        datos.pases_completados, jugador_id , partido_id
                            ))
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail= "No hay estadisticas de este jugador en este partido.")
        estadisticas_porteros_salida = EstadisticasPorterosSalidas(
                        minutos=datos.minutos, paradas=datos.paradas,
                        goles_encajados=datos.goles_encajados, pases_totales=datos.pases_totales,
                        pases_completados=datos.pases_completados, id=id_estadisticas_porteros,
                        jugador_id=jugador_id, partido_id= partido_id
                                                )
        con.commit()
    finally:
        con.close()
    return estadisticas_porteros_salida

# Endpoint para eliminar las estadisticas de un jugador en un partido.

@router.delete("/{partido_id}/{jugador_id}/estadisticas_porteros", status_code=204)
def eliminar_estadisticas_porteros(partido_id: int, jugador_id: int):
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consulta_eliminar_estadistica_porteros, (jugador_id, partido_id))
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="No hay estadísticas de este jugador en este partido.")
        con.commit()
    finally:
        con.close()
        