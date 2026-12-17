# Imports de librerias.

from fastapi import APIRouter, HTTPException
from database import conexion
from sqlite3 import IntegrityError
from schemas.estadistica import EstadisticasEntrada, EstadisticasSalidas

# Declaracion de router.

router = APIRouter(prefix= "/partidos", tags=["Estadisticas por partido"])

# Consultas SQL para los endpoints.

consulta_añadir_estadisticas = "INSERT INTO estadisticas (jugador_id, partido_id, minutos, tiros_totales, tiros_puerta, pases_totales, pases_completados, pases_interceptados, perdidas, recuperaciones, regates_intentados, regates_exitosos, goles, asistencias) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?);"
consulta_jugador_id = "SELECT * FROM jugadores WHERE id = ?;"
consulta_partido_id = "SELECT * FROM partidos WHERE id = ?;"
consulta_modificar_estadisticas = "UPDATE estadisticas SET minutos= ?, tiros_totales= ?, tiros_puerta = ?, pases_totales = ?, pases_completados = ?, pases_interceptados = ?, perdidas = ?, recuperaciones = ?, regates_intentados = ?, regates_exitosos = ?, goles = ?, asistencias = ? WHERE jugador_id = ? AND partido_id = ?;"
consulta_estadistica = "SELECT id FROM estadisticas WHERE jugador_id = ? AND partido_id = ?;"
consulta_eliminar_estadisticas = "DELETE FROM estadisticas WHERE jugador_id = ? AND partido_id = ?;"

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
        except IntegrityError:
            raise HTTPException(status_code=409, detail="Ya existe estadística de este jugador en este partido")
        id = cur.lastrowid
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


        