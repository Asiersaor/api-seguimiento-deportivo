# Punto de entrada del dashboard Streamlit.
# Consume la API (FastAPI) y delega cada vista en su módulo correspondiente.

import requests
import streamlit as st

from api import (
    obtener_jugadores,
    obtener_partidos,
    obtener_posiciones,
)
from componentes import dibujar_cabecera, panel
from configuracion import VISTAS
from estilos import CSS
from vistas.estadisticas import seccion_estadisticas
from vistas.jugadores import seccion_jugadores
from vistas.partidos import seccion_partidos
from vistas.perfil import seccion_perfil


def activar_vista(vista: str) -> None:
    st.session_state["vista"] = vista


def dibujar_navegacion(vista_actual: str) -> None:
    with st.container(border=True):
        panel("Navegación", "Cambia de vista")
        for indice, vista in enumerate(VISTAS):
            st.button(
                vista,
                key=f"nav_{indice}",
                type="primary" if vista == vista_actual else "secondary",
                width="stretch",
                on_click=activar_vista,
                args=(vista,),
            )


def cargar_datos_vista(vista: str) -> dict:
    """Pide a la API solo los datos que necesita la vista activa."""
    try:
        if vista == "Perfil":
            return {
                "jugadores": obtener_jugadores(),
                "posiciones": obtener_posiciones(),
            }
        if vista == "Jugadores":
            return {
                "jugadores": obtener_jugadores(),
                "posiciones": obtener_posiciones(),
            }
        if vista == "Partidos":
            return {"partidos": obtener_partidos()}
        return {
            "jugadores": obtener_jugadores(),
            "partidos": obtener_partidos(),
            "posiciones": obtener_posiciones(),
        }
    except requests.RequestException as error:
        st.error(
            "No se ha podido conectar con la API. "
            f"Arranca el backend con `uvicorn main:app --reload`.\n\nDetalle: {error}"
        )
        st.stop()


def main() -> None:
    st.set_page_config(page_title="Perfil de jugadores", page_icon="⚽", layout="wide")
    st.markdown(CSS, unsafe_allow_html=True)

    dibujar_cabecera()

    if st.session_state.get("vista") not in VISTAS:
        st.session_state["vista"] = VISTAS[0]
    vista = st.session_state["vista"]

    columna_contenido, columna_navegacion = st.columns([5, 1.35], gap="large")

    with columna_navegacion:
        dibujar_navegacion(vista)

    with columna_contenido:
        datos = cargar_datos_vista(vista)
        if vista == "Perfil":
            seccion_perfil(datos["jugadores"], datos["posiciones"])
        elif vista == "Jugadores":
            seccion_jugadores(datos["jugadores"], datos["posiciones"])
        elif vista == "Partidos":
            seccion_partidos(datos["partidos"])
        else:
            seccion_estadisticas(datos["jugadores"], datos["partidos"], datos["posiciones"])

    st.caption("API: ver configuración en `.env` o variable de entorno `API_URL`")


if __name__ == "__main__":
    main()
