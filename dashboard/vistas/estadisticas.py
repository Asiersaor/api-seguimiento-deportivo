# Vista para registrar, editar y borrar estadísticas de un jugador en un partido.

import html

import requests
import streamlit as st

from api import (
    llamar_api,
    obtener_estadisticas_jugador,
    obtener_estadisticas_porteros_jugador,
)
from componentes import guardar_aviso, mostrar_aviso, panel
from configuracion import (
    ETIQUETAS_TOTALES,
    ETIQUETAS_TOTALES_PORTERO,
    GRUPOS_ESTADISTICAS,
    GRUPOS_ESTADISTICAS_PORTERO,
)
from posiciones import es_portero


def seccion_estadisticas(
    jugadores: list[dict], partidos: list[dict], posiciones: list[dict]
) -> None:
    mostrar_aviso("estadisticas")

    if not jugadores or not partidos:
        st.info("Necesitas al menos un jugador y un partido para registrar estadísticas.")
        return

    with st.container(border=True):
        panel("Selección", "Elige el jugador y el partido")
        columna_jugador, columna_partido = st.columns(2, gap="large")
        with columna_jugador:
            opciones_jugador = {f"{j['nombre']} (#{j['dorsal']})": j for j in jugadores}
            elegido_jugador = st.selectbox(
                "Jugador", list(opciones_jugador), key="stats_jugador"
            )
            jugador = opciones_jugador[elegido_jugador]
        with columna_partido:
            opciones_partido = {
                f"J{p['jornada']} · vs {p['equipo_rival']} ({p['fecha']})": p for p in partidos
            }
            elegido_partido = st.selectbox(
                "Partido", list(opciones_partido), key="stats_partido"
            )
            partido = opciones_partido[elegido_partido]

    portero = es_portero(str(jugador["posicion"]), posiciones)
    try:
        if portero:
            filas = obtener_estadisticas_porteros_jugador(jugador["id"])
        else:
            filas = obtener_estadisticas_jugador(jugador["id"])
    except requests.RequestException as error:
        st.error(f"No se han podido cargar las estadísticas del jugador.\n\nDetalle: {error}")
        return

    existente = next((f for f in filas if f["partido_id"] == partido["id"]), None)
    sufijo = "estadisticas_porteros" if portero else "estadisticas"
    ruta = f"/partidos/{partido['id']}/{jugador['id']}/{sufijo}"
    grupos = GRUPOS_ESTADISTICAS_PORTERO if portero else GRUPOS_ESTADISTICAS
    etiquetas = ETIQUETAS_TOTALES_PORTERO if portero else ETIQUETAS_TOTALES

    with st.container(border=True):
        tipo = "de portero " if portero else ""
        if existente:
            panel(
                f"Editar estadísticas {tipo}".strip(),
                "Ya existen para este partido: se guardan con PUT",
            )
        else:
            panel(
                f"Registrar estadísticas {tipo}".strip(),
                "Todavía no existen para este partido: se guardan con POST",
            )

        with st.form(f"form_estadisticas_{jugador['id']}_{partido['id']}"):
            valores = {}
            for titulo_grupo, campos_grupo in grupos:
                st.markdown(
                    f'<div class="form-group-title">{html.escape(titulo_grupo)}</div>',
                    unsafe_allow_html=True,
                )
                columnas = st.columns(len(campos_grupo), gap="large")
                for columna, campo in zip(columnas, campos_grupo):
                    with columna:
                        valores[campo] = st.number_input(
                            etiquetas[campo],
                            min_value=0,
                            step=1,
                            value=int(existente[campo]) if existente else 0,
                            key=f"stats_{jugador['id']}_{partido['id']}_{campo}",
                        )
            guardar = st.form_submit_button(
                "Guardar cambios" if existente else "Registrar estadísticas",
                width="stretch",
            )

        if guardar:
            metodo = "PUT" if existente else "POST"
            ok, _ = llamar_api(metodo, ruta, valores)
            if ok:
                guardar_aviso(
                    "estadisticas",
                    "success",
                    "Estadísticas guardadas correctamente.",
                )
                st.rerun()

        if existente:
            confirmar = st.checkbox(
                f"Confirmo que quiero borrar las estadísticas de {jugador['nombre']} en este partido",
                key=f"confirmar_borrar_stats_{jugador['id']}_{partido['id']}",
            )
            if st.button(
                "Eliminar estadísticas",
                key=f"borrar_stats_{jugador['id']}_{partido['id']}",
                disabled=not confirmar,
                width="stretch",
            ):
                ok, _ = llamar_api("DELETE", ruta)
                if ok:
                    guardar_aviso(
                        "estadisticas", "success", "Estadísticas eliminadas."
                    )
                    st.rerun()
