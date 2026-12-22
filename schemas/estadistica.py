# Imports de librerias

from pydantic import BaseModel, Field

# Modelo de entrada de estadisticas.

class EstadisticasEntrada(BaseModel):
    minutos: int = Field(ge=0)
    tiros_totales: int = Field(ge=0)
    tiros_puerta: int = Field(ge=0)
    pases_totales: int = Field(ge=0)
    pases_completados: int = Field(ge=0)
    pases_interceptados: int = Field(ge=0)
    perdidas: int = Field(ge=0)
    recuperaciones: int = Field(ge=0)
    regates_intentados: int = Field(ge=0)
    regates_exitosos: int = Field(ge=0)
    goles: int = Field(ge=0)
    asistencias: int = Field(ge=0)

# Modelo de salida de estadisticas.

class EstadisticasSalidas(EstadisticasEntrada):
    id: int = Field(ge=0)
    jugador_id: int = Field(ge=0)
    partido_id: int = Field(ge=0)

class EstadisticasPorterosEntrada(BaseModel):
    minutos: int = Field(ge=0)
    paradas: int = Field(ge=0)
    goles_encajados: int = Field(ge=0)
    pases_totales: int = Field(ge=0)
    pases_completados: int = Field(ge=0)

class EstadisticasPorterosSalidas(EstadisticasPorterosEntrada):
    id: int = Field(ge=0)
    jugador_id: int = Field(ge=0)
    partido_id: int = Field(ge=0)