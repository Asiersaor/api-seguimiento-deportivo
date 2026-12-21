# Imports de librerias.

from fastapi import APIRouter, HTTPException
from schemas.partido import PartidoEntrada, PartidoSalida
from database import conexion

# Declaracion de router.

router = APIRouter(prefix="/partidos", tags=["Partidos jugados"])

# Consultas de SQL para los endpoints.
consulta_insertar_partido = "INSERT INTO partidos (jornada, equipo_rival, fecha, goles_a_favor, goles_en_contra) VALUES (%s, %s, %s, %s, %s) RETURNING id;"
consulta_obtener_partidos = "SELECT * FROM partidos;"
consultas_obtener_partido_especifico_id = "SELECT * FROM partidos WHERE id = %s;"
consulta_eliminar_partido = "DELETE FROM partidos WHERE id = %s;"
consulta_modificacion_partido = "UPDATE partidos SET jornada = %s, equipo_rival = %s, fecha = %s, goles_a_favor = %s, goles_en_contra = %s WHERE id = %s;"
consultas_obtener_partido_especifico_jornada = "SELECT * FROM partidos WHERE jornada = %s;"
consulta_eliminar_estadisticas_partido = "DELETE FROM estadisticas WHERE partido_id = %s;"

# Endpoint para añadir partidos.
@router.post("", response_model=PartidoSalida)
def añadir_partido(partido: PartidoEntrada):
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consulta_insertar_partido, (partido.jornada, partido.equipo_rival, partido.fecha, partido.goles_a_favor, partido.goles_en_contra))
        partido_id = cur.fetchone()["id"]
        partido_salida = PartidoSalida(jornada=partido.jornada, equipo_rival=partido.equipo_rival, fecha=partido.fecha, goles_a_favor=partido.goles_a_favor, goles_en_contra=partido.goles_en_contra, id=partido_id)
        con.commit()
    finally:
        con.close()
    return partido_salida

# Endpoint para consultar partidos.
@router.get("", response_model=list[PartidoSalida])
def consulta_partidos(jornada: int | None = None):
    con, cur = conexion.conexion_sql()
    try:
        if jornada is None:
            tupla = ()
            consulta = consulta_obtener_partidos
        else:
            tupla = (jornada,)
            consulta = consultas_obtener_partido_especifico_jornada
        cur.execute(consulta, tupla)
        partidos = cur.fetchall()
        lista_partidos = [dict(partido) for partido in partidos]
    finally:
        con.close()
    return lista_partidos

# Endpoint para consultar partidos especificos.
@router.get("/{partido_id}", response_model=PartidoSalida)
def consultas_partido_especifico(partido_id: int):
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consultas_obtener_partido_especifico_id,(partido_id,))
        partido = cur.fetchone()
        if partido is None:
            raise HTTPException(status_code=404, detail= "Este partido no existe.")
        partido_dic = dict(partido)
    finally:
        con.close()
    return partido_dic

# Endpoint para eliminar partidos especificos.
@router.delete("/{partido_id}", status_code=204)
def eliminar_partido(partido_id: int):
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consulta_eliminar_estadisticas_partido,(partido_id,))
        cur.execute(consulta_eliminar_partido,(partido_id,))
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail= "Este partido no existe.")
        con.commit()
    finally:
        con.close()

# Endpoint para modificar partidos especificos.
@router.put("/{partido_id}", response_model=PartidoSalida)
def modificar_partido(partido: PartidoEntrada, partido_id: int):
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consulta_modificacion_partido, (partido.jornada, partido.equipo_rival, partido.fecha, partido.goles_a_favor, partido.goles_en_contra, partido_id))
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail= "Este partido no existe.")
        partido_salida = PartidoSalida(jornada = partido.jornada, equipo_rival = partido.equipo_rival, fecha = partido.fecha, goles_a_favor = partido.goles_a_favor, goles_en_contra = partido.goles_en_contra, id = partido_id)
        con.commit()
    finally:
        con.close()
    return partido_salida
