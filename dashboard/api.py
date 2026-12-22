# Cliente HTTP del dashboard contra la API.

import requests
import streamlit as st

from configuracion import API_URL, TIMEOUT


def limpiar_cache() -> None:
    """Invalida los datos cacheados tras una operación de escritura."""
    st.cache_data.clear()


@st.cache_data(ttl=300, show_spinner=False)
def obtener_jugadores() -> list[dict]:
    respuesta = requests.get(f"{API_URL}/jugadores", timeout=TIMEOUT)
    respuesta.raise_for_status()
    return respuesta.json()


@st.cache_data(ttl=300, show_spinner=False)
def obtener_perfil(jugador_id: int) -> dict:
    respuesta = requests.get(f"{API_URL}/jugadores/{jugador_id}/perfil", timeout=TIMEOUT)
    respuesta.raise_for_status()
    return respuesta.json()


@st.cache_data(ttl=300, show_spinner=False)
def obtener_partidos() -> list[dict]:
    respuesta = requests.get(f"{API_URL}/partidos", timeout=TIMEOUT)
    respuesta.raise_for_status()
    return respuesta.json()


@st.cache_data(ttl=300, show_spinner=False)
def obtener_estadisticas_jugador(jugador_id: int) -> list[dict]:
    respuesta = requests.get(f"{API_URL}/jugadores/{jugador_id}/estadisticas", timeout=TIMEOUT)
    respuesta.raise_for_status()
    return respuesta.json()


@st.cache_data(ttl=300, show_spinner=False)
def obtener_estadisticas_porteros_jugador(jugador_id: int) -> list[dict]:
    respuesta = requests.get(
        f"{API_URL}/jugadores/{jugador_id}/estadisticas_porteros", timeout=TIMEOUT
    )
    respuesta.raise_for_status()
    return respuesta.json()


@st.cache_data(ttl=300, show_spinner=False)
def obtener_posiciones() -> list[dict]:
    respuesta = requests.get(f"{API_URL}/posiciones", timeout=TIMEOUT)
    respuesta.raise_for_status()
    return respuesta.json()


def extraer_detalle(respuesta: requests.Response) -> str:
    """Saca un mensaje legible del error que devuelve la API."""
    try:
        datos = respuesta.json()
    except ValueError:
        return respuesta.text or f"Error {respuesta.status_code}"
    detalle = datos.get("detail", datos)
    if isinstance(detalle, list):
        partes = []
        for error in detalle:
            campo = ".".join(str(parte) for parte in error.get("loc", []) if parte != "body")
            partes.append(f"{campo}: {error.get('msg', '')}")
        return "; ".join(partes)
    return str(detalle)


def llamar_api(metodo: str, ruta: str, datos: dict | None = None) -> tuple[bool, dict | list | None]:
    """Llama a la API y muestra el error si falla. Devuelve (ok, respuesta)."""
    try:
        respuesta = requests.request(metodo, f"{API_URL}{ruta}", json=datos, timeout=TIMEOUT)
    except requests.RequestException as error:
        st.error(f"No se ha podido conectar con la API. Detalle: {error}")
        return False, None
    if respuesta.status_code >= 400:
        st.error(f"Error {respuesta.status_code}: {extraer_detalle(respuesta)}")
        return False, None
    if metodo != "GET":
        limpiar_cache()
    if not respuesta.content:
        return True, None
    return True, respuesta.json()
