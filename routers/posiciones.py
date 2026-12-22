from fastapi import APIRouter
from services.posiciones import POSICIONES

router = APIRouter(tags=["Posibles posiciones para jugadores"])

@router.get("/posiciones")
def posiciones():
    return POSICIONES