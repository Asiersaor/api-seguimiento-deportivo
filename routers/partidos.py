# Imports de librerias.

from fastapi import APIRouter, HTTPException
from schemas.partido import Partido
from database import conexion
from typing import Optional

# Declaracion de router.

router = APIRouter(prefix="/partidos", tags=["Partidos jugados"])

consulta_insertar_partido = "INSERT INTO partidos (jornada, equipo_rival,fecha, goles_a_favor,goles_en_contra) VALUES (?,?,?,?,?);"
consulta_obtener_partidos = "SELECT * FROM partidos;"
consultas_obtener_partido_especifico_id = "SELECT * FROM partidos WHERE id = ?;"
consulta_eliminar_partido = "DELETE FROM partidos WHERE id = ?;"
consulta_modificacion_partido = "UPDATE partidos SET jornada = ? equipo_rival = ?, fecha = ?, goles_a_favor = ?, goles_en_contra = ? WHERE id = ?;"
consultas_obtener_partido_especifico_jornada = "SELECT * FROM partidos WHERE jornada = ?;"

# Endpoint para añadir partidos.

@router.post("")
async def añadir_partido(partido: Partido):
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consulta_insertar_partido, (partido.jornada, partido.equipo_rival, partido.fecha.isoformat(), partido.goles_a_favor, partido.goles_en_contra))
        con.commit()
    finally:
        con.close()
    return partido

# Endpoint para consultar partidos.
@router.get("")
async def consulta_partidos(jornada: int | None = None):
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
    finally:
        con.close()
    return partidos

@router.get("/{partido_id}")
async def consultas_partido_especifico(partido_id: int):
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consultas_obtener_partido_especifico_id,(partido_id,))
        partido = cur.fetchone()
        if partido is None:
            raise HTTPException(status_code=404, detail= "Este partido no existe.")
    finally:
        con.close()
    return partido

@router.delete("/{partido_id}", status_code=204)
async def eliminar_partido(partido_id: int):
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consulta_eliminar_partido,(partido_id,))
        con.commit()
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail= "Este partido no existe.")
    finally:
        con.close()

@router.put("/{partido_id}")
async def modificar_partido(partido: Partido, partido_id: int):
    con, cur = conexion.conexion_sql()
    try:
        cur.execute(consulta_modificacion_partido, (partido.jornada, partido.equipo_rival, partido.fecha.isoformat(), partido.goles_a_favor, partido.goles_en_contra, partido_id))
        con.commit()
        if cur.rowcount == 0:
            raise HTTPException(status_code=404, detail= "Este partido no existe.")
    finally:
        con.close()
    return partido
