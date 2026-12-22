# Vista de perfil de rendimiento de un jugador.

import requests
import streamlit as st

from api import obtener_perfil
from componentes import (
    dibujar_barras_ejes,
    dibujar_ficha_jugador,
    dibujar_kpis,
    dibujar_totales,
    es_perfil_portero,
    grafico_radar,
    panel,
)
from configuracion import (
    ETIQUETAS_RADAR,
    ETIQUETAS_RADAR_PORTERO,
    ETIQUETAS_TOTALES,
    ETIQUETAS_TOTALES_PORTERO,
)
from posiciones import normalizar


def seccion_perfil(jugadores: list[dict], posiciones: list[dict]) -> None:
    if not jugadores:
        st.info("No hay jugadores registrados todavía. Crea el primero en la pestaña **Jugadores**.")
        return

    with st.sidebar:
        st.markdown(
            '<div class="sidebar-brand">⚽ Panel de jugador</div>'
            '<div class="sidebar-sub">Busca por nombre, equipo o dorsal</div>',
            unsafe_allow_html=True,
        )
        busqueda = st.text_input("Buscar jugador", placeholder="Ej.: Asier, Alonso, 20")
        texto = normalizar(busqueda)
        filtrados = [
            jugador
            for jugador in jugadores
            if texto in normalizar(f"{jugador['nombre']} {jugador['equipo']} {jugador['dorsal']}")
        ]
        if not filtrados:
            st.warning("No hay jugadores que coincidan con la búsqueda.")
            return
        st.caption(f"Resultados: {len(filtrados)}")
        etiquetas = [f"{j['nombre']} (#{j['dorsal']}) · {j['equipo']}" for j in filtrados]
        elegido = st.radio("Jugador", etiquetas, label_visibility="collapsed")
        jugador = filtrados[etiquetas.index(elegido)]
        if st.button("Actualizar datos", width="stretch"):
            st.rerun()

    try:
        perfil = obtener_perfil(jugador["id"])
    except requests.RequestException as error:
        st.error(f"No se ha podido cargar el perfil del jugador.\n\nDetalle: {error}")
        return

    totales = perfil["totales"]
    radar = perfil["radar"]
    partidos_jugados = perfil["partidos_jugados"]

    if es_perfil_portero(perfil):
        etiquetas_radar = ETIQUETAS_RADAR_PORTERO
        etiquetas_totales = ETIQUETAS_TOTALES_PORTERO
        titulo_radar = "Radar de portero"
        subtitulo_radar = "Paradas, seguridad y distribución sobre 100"
    else:
        etiquetas_radar = ETIQUETAS_RADAR
        etiquetas_totales = ETIQUETAS_TOTALES
        titulo_radar = "Radar de rendimiento"
        subtitulo_radar = "Fortalezas y debilidades sobre 100"

    dibujar_ficha_jugador(jugador, posiciones)
    dibujar_kpis(perfil)

    if partidos_jugados == 0:
        st.info("Este jugador todavía no tiene estadísticas registradas.")

    izquierda, derecha = st.columns([3, 2], gap="large")

    with izquierda:
        with st.container(border=True):
            panel(titulo_radar, subtitulo_radar)
            st.plotly_chart(
                grafico_radar(radar, etiquetas_radar),
                width="stretch",
                config={"displayModeBar": False},
            )

    with derecha:
        with st.container(border=True):
            panel("Puntuación por eje", "Valor de cada dimensión del radar")
            st.markdown('<div style="height: 6px"></div>', unsafe_allow_html=True)
            dibujar_barras_ejes(radar, etiquetas_radar)
            # Aire al final para que la última barra no quede pegada al borde del panel.
            st.markdown('<div style="height: 14px"></div>', unsafe_allow_html=True)

    with st.container(border=True):
        panel("Totales acumulados", "Suma de las estadísticas de todos sus partidos")
        dibujar_totales(totales, etiquetas_totales)
        # Aire al final para que la última fila no quede pegada al borde del panel.
        st.markdown('<div style="height: 14px"></div>', unsafe_allow_html=True)
