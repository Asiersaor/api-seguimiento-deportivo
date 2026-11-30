# Imports de librerias.

from pydantic import BaseModel, Field
from datetime import date

# Modelo de entrada de partido.

class PartidoEntrada(BaseModel):
    jornada: int = Field(gt=0)
    equipo_rival: str
    fecha: date
    goles_a_favor: int = Field(ge=0)
    goles_en_contra: int = Field(ge=0)

# Modelo de salida de partido.

class PartidoSalida(PartidoEntrada):
    id: int