# Imports de librerias.

from contextlib import asynccontextmanager
from fastapi import FastAPI
from routers import partidos, estadisticas, jugadores, posiciones
from database.conexion import crear_tablas
# Declaracion de aplicacion.

@asynccontextmanager
async def lifespan(app: FastAPI):
    crear_tablas()
    yield

app = FastAPI(title="API Estadisticas Futbolistas", lifespan=lifespan)

#routers

app.include_router(partidos.router)
app.include_router(estadisticas.router)
app.include_router(jugadores.router)
app.include_router(posiciones.router)

# Operacion de inicio.

@app.get("/")
async def inicio():
    return {"mensaje": "API en funcionamiento"}


