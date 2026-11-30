# Imports de librerias.

from fastapi import APIRouter
from database import conexion
from schemas.estadistica import EstadisticasEntrada, EstadisticasSalidas

# Declaracion de router.

router = APIRouter(prefix= "/estadisticas", tags=["Estadisticas por partido"])

# Consultas SQL para los endpoints.

consulta_añadir_jugador = "INSERT INTO estadisticas (minutos, tiros_totales, tiros_puerta, pases_totales, pases_completados, pases_interceptados, perdidas, recuperaciones, regates_intentados, regates_exitosos, goles, asistencias, id_jugador) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?);"

#@router.post("", response_model=EstadisticasSalidas)
#def añadir_estadisticas(jugador: EstadisticasEntrada):
#    con, cur = conexion.conexion_sql()
#        cur.execute(consulta_añadir_jugador, 
#    try:
#                    (
#                        jugador.minutos, 
#                        jugador.tiros_totales, 
#                        jugador.pases_totales, 
#                        jugador.tiros_puerta, 
#                        jugador.pases_completados, 
#                        jugador.pases_interceptados, 
#                        jugador.perdidas, 
#                        jugador.recuperaciones, 
#                        jugador.regates_intentados, 
#                        jugador.regates_exitosos, 
#                        jugador.goles, 
#                        jugador.asistencias,
#                        jugador.jugador_id,
#                        ))
#        jugador_identificador = cur.lastrowid
#        objeto_jugador = EstadisticasSalidas(
#                                            minutos=jugador.minutos,
#                                            tiros_totales=jugador.tiros_totales,
#                                            tiros_puerta=jugador.tiros_puerta, 
#                                            pases_totales=jugador.pases_totales,
#                                            pases_completados=jugador.pases_completados,
#                                            pases_interceptados=jugador.pases_interceptados,
#                                            perdidas=jugador.perdidas,
#                                            recuperaciones=jugador.recuperaciones,
#                                            regates_intentados=jugador.regates_intentados,
#                                            regates_exitosos=jugador.regates_exitosos,
#                                            goles=jugador.goles,
#                                            asistencias=jugador.asistencias,
#                                            jugador_id=jugador.jugador_id,
#                                            id=jugador_identificador,
#                                            partido_id=jugador.partido_id
#                                            )
#       con.commit()
#    finally:
#        con.close()
#    return objeto_jugador

# Operacion de acceso a los partidos.