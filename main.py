# Imports de librerias.

from fastapi import FastAPI
from routers import partidos, estadisticas
from database.conexion import crear_tablas

# Declaracion de aplicacion.

app = FastAPI(title="API Estadisticas Futbolistas")
crear_tablas()

#routers

app.include_router(partidos.router)
app.include_router(estadisticas.router)

# Operacion de inicio.

@app.get("/")
async def inicio():
    return {"mensaje": "API en funcionamiento"}


