# Vista de gestión de jugadores.

import streamlit as st

from api import llamar_api
from componentes import guardar_aviso, mostrar_aviso, panel
from posiciones import opciones_posiciones


def seccion_jugadores(jugadores: list[dict], posiciones: list[dict]) -> None:
    mostrar_aviso("jugadores")

    columna_crear, columna_editar = st.columns(2, gap="large")

    with columna_crear:
        with st.container(border=True):
            panel("Nuevo jugador", "Se guarda con POST /jugadores")
            with st.form("form_crear_jugador", clear_on_submit=True):
                nombre = st.text_input("Nombre")
                dorsal = st.number_input("Dorsal", min_value=1, step=1, value=1)
                etiquetas_pos, valores_pos, _ = opciones_posiciones(posiciones)
                posicion_etiqueta = st.selectbox(
                    "Posición", etiquetas_pos, key="crear_posicion"
                )
                equipo = st.text_input("Equipo")
                crear = st.form_submit_button("Crear jugador", width="stretch")
            if crear:
                if not nombre.strip() or not equipo.strip():
                    st.warning("Completa nombre y equipo.")
                else:
                    ok, _ = llamar_api(
                        "POST",
                        "/jugadores",
                        {
                            "nombre": nombre.strip(),
                            "dorsal": int(dorsal),
                            "posicion": valores_pos[posicion_etiqueta],
                            "equipo": equipo.strip(),
                        },
                    )
                    if ok:
                        guardar_aviso("jugadores", "success", f"Jugador {nombre.strip()} creado.")
                        st.rerun()

    with columna_editar:
        with st.container(border=True):
            panel("Editar o eliminar", "Selecciona un jugador de la lista")
            if not jugadores:
                st.caption("No hay jugadores que editar.")
            else:
                opciones = {f"{j['nombre']} (#{j['dorsal']})": j for j in jugadores}
                elegido = st.selectbox("Jugador a editar", list(opciones), key="admin_jugador")
                jugador = opciones[elegido]

                with st.form(f"form_editar_jugador_{jugador['id']}"):
                    nombre = st.text_input("Nombre", value=jugador["nombre"])
                    dorsal = st.number_input(
                        "Dorsal", min_value=1, step=1, value=int(jugador["dorsal"])
                    )
                    etiquetas_pos, valores_pos, indice_pos = opciones_posiciones(
                        posiciones, str(jugador["posicion"])
                    )
                    posicion_etiqueta = st.selectbox(
                        "Posición",
                        etiquetas_pos,
                        index=indice_pos,
                        key=f"editar_posicion_{jugador['id']}",
                    )
                    equipo = st.text_input("Equipo", value=jugador["equipo"])
                    guardar = st.form_submit_button("Guardar cambios", width="stretch")

                if guardar:
                    if not nombre.strip() or not equipo.strip():
                        st.warning("Completa nombre y equipo.")
                    else:
                        ok, _ = llamar_api(
                            "PUT",
                            f"/jugadores/{jugador['id']}",
                            {
                                "nombre": nombre.strip(),
                                "dorsal": int(dorsal),
                                "posicion": valores_pos[posicion_etiqueta],
                                "equipo": equipo.strip(),
                            },
                        )
                        if ok:
                            guardar_aviso(
                                "jugadores", "success", f"Jugador {nombre.strip()} actualizado."
                            )
                            st.rerun()

                confirmar = st.checkbox(
                    f"Confirmo que quiero eliminar a {jugador['nombre']}",
                    key=f"confirmar_borrar_jugador_{jugador['id']}",
                )
                if st.button(
                    "Eliminar jugador",
                    key=f"borrar_jugador_{jugador['id']}",
                    disabled=not confirmar,
                    width="stretch",
                ):
                    ok, _ = llamar_api("DELETE", f"/jugadores/{jugador['id']}")
                    if ok:
                        guardar_aviso(
                            "jugadores", "success", f"Jugador {jugador['nombre']} eliminado."
                        )
                        st.rerun()
