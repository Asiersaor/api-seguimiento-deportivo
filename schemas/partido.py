# Imports de librerias.

from pydantic import BaseModel, Field
from datetime import date

# Modelo de partido.

class Partido(BaseModel):
    jornada: int = Field(gt=0)
    equipo_rival: str
    fecha: date
    goles_a_favor: int = Field(ge=0)
    goles_en_contra: int = Field(ge=0)
    
class Identificador(Partido):
    id: int