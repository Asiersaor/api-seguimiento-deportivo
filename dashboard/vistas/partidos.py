# Vista de gestión de partidos.

from datetime import date

import streamlit as st

from api import llamar_api
from componentes import guardar_aviso, mostrar_aviso, panel


def seccion_partidos(partidos: list[dict]) -> None:
    mostrar_aviso("partidos")

    columna_crear, columna_editar = st.columns(2, gap="large")

    with columna_crear:
        with st.container(border=True):
            panel("Nuevo partido", "Se guarda con POST /partidos")
            with st.form("form_crear_partido", clear_on_submit=True):
                jornada = st.number_input("Jornada", min_value=1, step=1, value=1)
                equipo_rival = st.text_input("Equipo rival")
                fecha = st.date_input("Fecha")
                goles_a_favor = st.number_input("Goles a favor", min_value=0, step=1, value=0)
                goles_en_contra = st.number_input("Goles en contra", min_value=0, step=1, value=0)
                crear = st.form_submit_button("Crear partido", width="stretch")
            if crear:
                if not equipo_rival.strip():
                    st.warning("Indica el equipo rival.")
                else:
                    ok, _ = llamar_api(
                        "POST",
                        "/partidos",
                        {
                            "jornada": int(jornada),
                            "equipo_rival": equipo_rival.strip(),
                            "fecha": fecha.isoformat(),
                            "goles_a_favor": int(goles_a_favor),
                            "goles_en_contra": int(goles_en_contra),
                        },
                    )
                    if ok:
                        guardar_aviso(
                            "partidos", "success", f"Partido contra {equipo_rival.strip()} creado."
                        )
                        st.rerun()

    with columna_editar:
        with st.container(border=True):
            panel("Editar o eliminar", "Selecciona un partido de la lista")
            if not partidos:
                st.caption("No hay partidos que editar.")
            else:
                opciones = {
                    f"J{p['jornada']} · vs {p['equipo_rival']} ({p['fecha']})": p for p in partidos
                }
                elegido = st.selectbox("Partido a editar", list(opciones), key="admin_partido")
                partido = opciones[elegido]
                try:
                    fecha_valor = date.fromisoformat(str(partido["fecha"]))
                except ValueError:
                    fecha_valor = date.today()

                with st.form(f"form_editar_partido_{partido['id']}"):
                    jornada = st.number_input(
                        "Jornada", min_value=1, step=1, value=int(partido["jornada"])
                    )
                    equipo_rival = st.text_input("Equipo rival", value=partido["equipo_rival"])
                    fecha = st.date_input("Fecha", value=fecha_valor)
                    goles_a_favor = st.number_input(
                        "Goles a favor", min_value=0, step=1, value=int(partido["goles_a_favor"])
                    )
                    goles_en_contra = st.number_input(
                        "Goles en contra", min_value=0, step=1, value=int(partido["goles_en_contra"])
                    )
                    guardar = st.form_submit_button("Guardar cambios", width="stretch")

                if guardar:
                    if not equipo_rival.strip():
                        st.warning("Indica el equipo rival.")
                    else:
                        ok, _ = llamar_api(
                            "PUT",
                            f"/partidos/{partido['id']}",
                            {
                                "jornada": int(jornada),
                                "equipo_rival": equipo_rival.strip(),
                                "fecha": fecha.isoformat(),
                                "goles_a_favor": int(goles_a_favor),
                                "goles_en_contra": int(goles_en_contra),
                            },
                        )
                        if ok:
                            guardar_aviso(
                                "partidos",
                                "success",
                                f"Partido contra {equipo_rival.strip()} actualizado.",
                            )
                            st.rerun()

                confirmar = st.checkbox(
                    f"Confirmo que quiero eliminar el partido contra {partido['equipo_rival']}",
                    key=f"confirmar_borrar_partido_{partido['id']}",
                )
                if st.button(
                    "Eliminar partido",
                    key=f"borrar_partido_{partido['id']}",
                    disabled=not confirmar,
                    width="stretch",
                ):
                    ok, _ = llamar_api("DELETE", f"/partidos/{partido['id']}")
                    if ok:
                        guardar_aviso(
                            "partidos",
                            "success",
                            f"Partido contra {partido['equipo_rival']} eliminado.",
                        )
                        st.rerun()
