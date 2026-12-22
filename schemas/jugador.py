# Imports de librerias.

from pydantic import BaseModel, Field

# Modelo de entrada de jugador.

class JugadorEntrada(BaseModel):
    nombre: str
    posicion: str
    dorsal: int = Field(gt=0)
    equipo: str

# Modelo de salida de jugador.

class JugadorSalida(JugadorEntrada):
    id: int
