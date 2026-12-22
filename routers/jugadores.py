# Imports de librerias.

from fastapi import APIRouter, HTTPException
from database import conexion
from schemas.jugador import JugadorEntrada, JugadorSalida
from schemas.estadistica import EstadisticasPorterosSalidas, EstadisticasSalidas
from schemas.perfil import PerfilJugadorSalida, PerfilPorterosSalida
from services.analisis import calcular_perfil, calcular_perfil_porteros
from services.posiciones import existe_posicion, familia_posicion

# Declaracion de router.

router = APIRouter(prefix= "/jugadores", tags=["Jugadores"])

# Consultas SQL para los Endpoints
consulta_añadir_jugador = "INSERT INTO jugadores (nombre, dorsal, posicion, equipo) VALUES (%s, %s, %s, %s) RETURNING id;"
consulta_jugadores_totales = "SELECT * FROM jugadores;"
consulta_jugador = "SELECT * FROM jugadores WHERE id = %s;"
consulta_eliminar_jugador = "DELETE FROM jugadores WHERE id = %s;"
consulta_modificacion_jugador = "UPDATE jugadores SET nombre = %s, dorsal = %s, posicion = %s, equipo = %s WHERE id = %s;"
consulta_eliminar_estadisticas_jugador = "DELETE FROM estadisticas WHERE jugador_id = %s;"
consulta_estadisticas = "SELECT * FROM estadisticas WHERE jugador_id = %s;"
consulta_estadisticas_porteros = "SELECT * FROM estadisticas_porteros WHERE jugador_id = %s;"

# Endpoint para añadir jugadores.
@router.post("",response_model=JugadorSalida)
def añadir_jugador(jugador: JugadorEntrada):
    con, cur = conexion.conexion_sql()
    try:
        if not existe_posicion(jugador.posicion):
            raise HTTPException(status_code=422, detail="Posicion invalida.")
        cur.execute(consulta_añadir_jugador, (jugador.nombre, jugador.dorsal, jugador.posicion, jugador.equipo))
        jugador_identificador = cur.fetchone()["id"]
        objeto_jugador = JugadorSalida(nombre=jugador.nombre, dorsal=jugador.dorsal, posicion=jugador.posicion, equipo=jugador.equipo, id=jugador_identificador)
        con.commit()
    finally:
        con.close()
    return objeto_jugador

# Endpoint para consultar jugadores.
@router.get("", response_model=list[JugadorSalida])
def consulta_jugadores():
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consulta_jugadores_totales)
        jugadores = cur.fetchall()
        lista_jugadores = [dict(jugador) for jugador in jugadores]
    finally:
        con.close()
    return lista_jugadores

# Enpoint para consultar jugadores especificos.
@router.get("/{jugador_id}", response_model=JugadorSalida)
def consulta_jugador_especifico(jugador_id: int):
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consulta_jugador, (jugador_id,))
        jugador = cur.fetchone()
        if jugador is None:
            raise HTTPException(status_code=404, detail="No se ha encontrado al jugador")
        jugador_dict = dict(jugador)
    finally:
        con.close()
    return jugador_dict

# Enpoint para eliminar jugadores especificos.
@router.delete("/{jugador_id}", status_code=204)
def eliminar_jugador(jugador_id: int):
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consulta_eliminar_estadisticas_jugador, (jugador_id,))
        cur.execute(consulta_eliminar_jugador, (jugador_id,))
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="No se ha encontrado al jugador")
        con.commit()
    finally:
        con.close()

# Enpoint para modificar jugadores especificos.
@router.put("/{jugador_id}", response_model=JugadorSalida)
def modificar_jugador(jugador: JugadorEntrada, jugador_id: int):
    con, cur = conexion.conexion_sql()
    try:
        if not existe_posicion(jugador.posicion):
            raise HTTPException(status_code=422, detail="Posicion invalida.")
        cur.execute(consulta_modificacion_jugador, (jugador.nombre, jugador.dorsal, jugador.posicion, jugador.equipo, jugador_id))
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail="No se ha encontrado al jugador")
        objeto_jugador = JugadorSalida(nombre=jugador.nombre, dorsal=jugador.dorsal, posicion=jugador.posicion, equipo=jugador.equipo, id=jugador_id)
        con.commit()
    finally:
        con.close()
    return objeto_jugador

@router.get("/{jugador_id}/estadisticas", response_model=list[EstadisticasSalidas])
def consultar_estadisticas(jugador_id: int):
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consulta_jugador,(jugador_id,))
        busqueda_jugador = cur.fetchone()
        if busqueda_jugador is None:
            raise HTTPException(status_code=404, detail="No se ha encontrado este jugador.")
        cur.execute(consulta_estadisticas, (jugador_id,))
        estadistica_jugador = cur.fetchall()
        estadisticas = [dict(jugador) for jugador in estadistica_jugador]
    finally:
        con.close()
    return estadisticas

@router.get("/{jugador_id}/estadisticas_porteros", response_model=list[EstadisticasPorterosSalidas])
def consultar_estadisticas_porteros(jugador_id: int):
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consulta_jugador, (jugador_id,))
        if cur.fetchone() is None:
            raise HTTPException(status_code=404, detail="No se ha encontrado este jugador.")
        cur.execute(consulta_estadisticas_porteros, (jugador_id,))
        estadisticas = [dict(fila) for fila in cur.fetchall()]
    finally:
        con.close()
    return estadisticas

@router.get("/{jugador_id}/perfil", response_model=PerfilJugadorSalida | PerfilPorterosSalida)
def consultar_perfil(jugador_id: int):
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consulta_jugador, (jugador_id,))
        jugador = cur.fetchone()
        if jugador is None:
            raise HTTPException(status_code=404, detail="No se ha encontrado este jugador.")
        if familia_posicion(jugador["posicion"]) == "portero":
            cur.execute(consulta_estadisticas_porteros, (jugador_id,))
            filas = [dict(jugador) for jugador in cur.fetchall()]
            perfil = calcular_perfil_porteros(filas)
        else:
            cur.execute(consulta_estadisticas, (jugador_id,))
            filas = [dict(jugador) for jugador in cur.fetchall()]
            perfil = calcular_perfil(filas, jugador["posicion"])
        perfil = {"jugador_id": jugador_id, **perfil}
    finally:
        con.close()
    return perfil
