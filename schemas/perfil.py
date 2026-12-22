from pydantic import BaseModel
from schemas.estadistica import EstadisticasEntrada, EstadisticasPorterosEntrada

class RadarSalida(BaseModel):
    pase: float
    regate: float
    tiro: float
    defensa: float
    participacion: float
    eficacia: float

class PerfilJugadorSalida(BaseModel):
    jugador_id: int
    partidos_jugados: int
    totales: EstadisticasEntrada
    radar: RadarSalida

class RadarPorterosSalida(BaseModel):
    paradas: float
    seguridad: float
    porteria_cero: float
    participacion: float
    pase: float

class PerfilPorterosSalida(BaseModel):
    jugador_id: int
    partidos_jugados: int
    totales: EstadisticasPorterosEntrada
    radar: RadarPorterosSalida