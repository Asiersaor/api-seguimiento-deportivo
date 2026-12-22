# Punto de entrada del dashboard Streamlit.
# Consume la API (FastAPI) y delega cada vista en su módulo correspondiente.

import requests
import streamlit as st

from api import obtener_jugadores, obtener_partidos, obtener_posiciones
from componentes import dibujar_cabecera, panel
from configuracion import VISTAS
from estilos import CSS
from vistas.estadisticas import seccion_estadisticas
from vistas.jugadores import seccion_jugadores
from vistas.partidos import seccion_partidos
from vistas.perfil import seccion_perfil


def dibujar_navegacion() -> None:
    with st.container(border=True):
        panel("Navegación", "Cambia de vista")
        actual = st.session_state.get("vista", VISTAS[0])
        for indice, vista in enumerate(VISTAS):
            if st.button(
                vista,
                key=f"nav_{indice}",
                type="primary" if vista == actual else "secondary",
                width="stretch",
            ):
                st.session_state["vista"] = vista
                st.rerun()


def main() -> None:
    st.set_page_config(page_title="Perfil de jugadores", page_icon="⚽", layout="wide")
    st.markdown(CSS, unsafe_allow_html=True)

    dibujar_cabecera()

    try:
        jugadores = obtener_jugadores()
        partidos = obtener_partidos()
        posiciones = obtener_posiciones()
    except requests.RequestException as error:
        st.error(
            "No se ha podido conectar con la API. "
            f"Arranca el backend con `uvicorn main:app --reload`.\n\nDetalle: {error}"
        )
        st.stop()

    vista = st.session_state.get("vista", VISTAS[0])
    if vista not in VISTAS:
        vista = VISTAS[0]
        st.session_state["vista"] = vista

    columna_contenido, columna_navegacion = st.columns([5, 1.35], gap="large")

    with columna_contenido:
        if vista == "Perfil":
            seccion_perfil(jugadores, posiciones)
        elif vista == "Jugadores":
            seccion_jugadores(jugadores, posiciones)
        elif vista == "Partidos":
            seccion_partidos(partidos)
        else:
            seccion_estadisticas(jugadores, partidos, posiciones)

    with columna_navegacion:
        dibujar_navegacion()

    st.caption("API: ver configuración en `.env` o variable de entorno `API_URL`")


if __name__ == "__main__":
    main()
