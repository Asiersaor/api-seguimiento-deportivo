# Imports de librerias.

from pydantic import BaseModel, Field
from typing import Literal

# Modelo de entrada de eventos.

class EventoEntrada(BaseModel):
    tipo: Literal["pase","tiro","regate","recuperacion","perdida","duelo"]
    minuto: int = Field(ge=0, le=120)
    x: float = Field(ge=0, le=100)
    y: float = Field(ge=0, le=100)
    exito: bool

# Modelo de salida de eventos.

class EventoSalida(EventoEntrada):
    id: int
    partido_id: int 
    jugador_id: int 