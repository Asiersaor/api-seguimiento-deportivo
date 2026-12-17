# Dashboard Streamlit para visualizar el perfil de rendimiento de los jugadores.
# Consume la API (FastAPI) y dibuja los datos; todos los calculos los hace el backend.

import html
import os
import unicodedata
from datetime import date

import plotly.graph_objects as go
import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")
TIMEOUT = 5

ETIQUETAS_TOTALES = {
    "minutos": "Minutos",
    "tiros_totales": "Tiros totales",
    "tiros_puerta": "Tiros a puerta",
    "pases_totales": "Pases totales",
    "pases_completados": "Pases completados",
    "pases_interceptados": "Pases interceptados",
    "perdidas": "Perdidas",
    "recuperaciones": "Recuperaciones",
    "regates_intentados": "Regates intentados",
    "regates_exitosos": "Regates exitosos",
    "goles": "Goles",
    "asistencias": "Asistencias",
}

ETIQUETAS_RADAR = {
    "pase": "Pase",
    "regate": "Regate",
    "tiro": "Tiro",
    "defensa": "Defensa",
    "participacion": "Participación",
    "eficacia": "Eficacia",
}

def normalizar(texto: str) -> str:
    """Pasa el texto a minusculas y sin acentos para comparar busquedas."""
    sin_acentos = unicodedata.normalize("NFKD", str(texto)).encode("ascii", "ignore").decode("ascii")
    return sin_acentos.lower().strip()


ICONOS = {
    "partidos": (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" '
        'height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>'
    ),
    "minutos": (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/>'
        '<path d="M12 7v5l3 2"/></svg>'
    ),
    "goles": (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/>'
        '<circle cx="12" cy="12" r="3"/><path d="M12 3v6M12 15v6M3 12h6M15 12h6"/></svg>'
    ),
    "asistencias": (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round"><path d="M7 17L17 7"/>'
        '<path d="M8 7h9v9"/></svg>'
    ),
    "pases": (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round"><path d="M3 17l6-6 4 4 7-7"/>'
        '<path d="M14 8h6v6"/></svg>'
    ),
}

CSS = """
<style>
:root {
    --panel: #111A2E;
    --panel-2: #0F172A;
    --border: #1E293B;
    --muted: #94A3B8;
    --cyan: #22D3EE;
    --green: #22C55E;
}

.block-container {
    padding-top: 4.5rem;
    padding-bottom: 2.5rem;
    max-width: 1400px;
}

/* Barra superior */
.topbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    background: linear-gradient(135deg, #111A2E 0%, #0D1628 100%);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 16px 22px;
    margin-bottom: 22px;
}
.brand {
    display: flex;
    align-items: center;
    gap: 14px;
}
.brand-mark {
    width: 46px;
    height: 46px;
    border-radius: 12px;
    display: grid;
    place-items: center;
    font-size: 1.5rem;
    background: rgba(34, 211, 238, 0.1);
    border: 1px solid rgba(34, 211, 238, 0.35);
    box-shadow: 0 0 22px rgba(34, 211, 238, 0.18);
}
.brand-title {
    font-size: 1.02rem;
    font-weight: 800;
    letter-spacing: 0.12em;
    color: #F8FAFC;
}
.brand-sub {
    font-size: 0.78rem;
    color: var(--muted);
    margin-top: 2px;
}
.topbar-tag {
    font-size: 0.72rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--cyan);
    border: 1px solid rgba(34, 211, 238, 0.35);
    background: rgba(34, 211, 238, 0.08);
    padding: 6px 12px;
    border-radius: 999px;
    white-space: nowrap;
}

/* Ficha del jugador */
.player-hero {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 14px;
    margin-bottom: 16px;
}
.player-name {
    font-size: 1.9rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: #F8FAFC;
    line-height: 1.1;
}
.chips {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
}
.chip {
    font-size: 0.8rem;
    color: #CBD5E1;
    background: var(--panel);
    border: 1px solid var(--border);
    padding: 6px 12px;
    border-radius: 999px;
}
.chip strong { color: #F8FAFC; }

/* Tarjetas KPI */
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(5, minmax(0, 1fr));
    gap: 14px;
    margin: 4px 0 20px;
}
.kpi-card {
    background: linear-gradient(180deg, #121C33 0%, #0F172A 100%);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 15px 17px;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.25);
    position: relative;
    overflow: hidden;
}
.kpi-card::after {
    content: "";
    position: absolute;
    inset: 0 0 auto 0;
    height: 2px;
    background: var(--accent);
    opacity: 0.9;
}
.kpi-card.cyan { --accent: var(--cyan); --accent-soft: rgba(34, 211, 238, 0.12); --accent-border: rgba(34, 211, 238, 0.3); }
.kpi-card.green { --accent: var(--green); --accent-soft: rgba(34, 197, 94, 0.12); --accent-border: rgba(34, 197, 94, 0.3); }
.kpi-head {
    display: flex;
    align-items: center;
    gap: 10px;
}
.kpi-icon {
    width: 34px;
    height: 34px;
    border-radius: 9px;
    display: grid;
    place-items: center;
    color: var(--accent);
    background: var(--accent-soft);
    border: 1px solid var(--accent-border);
    flex-shrink: 0;
}
.kpi-icon svg { width: 18px; height: 18px; }
.kpi-label {
    font-size: 0.7rem;
    letter-spacing: 0.07em;
    text-transform: uppercase;
    color: var(--muted);
    font-weight: 600;
}
.kpi-value {
    font-size: 1.95rem;
    font-weight: 700;
    color: #F8FAFC;
    line-height: 1.1;
    margin-top: 12px;
}
.kpi-unit {
    font-size: 0.78rem;
    color: var(--muted);
    font-weight: 500;
    margin-left: 4px;
}
@media (max-width: 1050px) { .kpi-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
@media (max-width: 680px) { .kpi-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } }

/* Paneles */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(180deg, #121C33 0%, #0E1729 100%);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 6px 4px;
    box-shadow: 0 12px 30px rgba(0, 0, 0, 0.22);
}
.panel-title {
    font-size: 0.92rem;
    font-weight: 700;
    letter-spacing: 0.07em;
    text-transform: uppercase;
    color: #F8FAFC;
    margin-bottom: 2px;
}
.panel-sub {
    font-size: 0.78rem;
    color: var(--muted);
    margin-bottom: 8px;
}

/* Barras por eje */
.axis-item { margin-bottom: 14px; }
.axis-item:last-child { margin-bottom: 0; }
.axis-head {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    font-size: 0.86rem;
    color: #E2E8F0;
    margin-bottom: 6px;
}
.axis-val { font-weight: 700; color: var(--cyan); }
.axis-val.green { color: var(--green); }
.axis-track {
    height: 9px;
    background: #0B1220;
    border: 1px solid var(--border);
    border-radius: 999px;
    overflow: hidden;
}
.axis-fill {
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #0891B2, #22D3EE);
}
.axis-fill.green { background: linear-gradient(90deg, #16A34A, #4ADE80); }

/* Totales */
.totales-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 10px;
    margin-top: 6px;
}
.total-item {
    background: #0B1220;
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 10px 13px;
}
.total-label {
    font-size: 0.68rem;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: var(--muted);
}
.total-value {
    font-size: 1.25rem;
    font-weight: 700;
    color: #F8FAFC;
    margin-top: 2px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #0D1628;
    border-right: 1px solid var(--border);
}
.sidebar-brand {
    font-size: 0.9rem;
    font-weight: 800;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #F8FAFC;
    margin-bottom: 2px;
}
.sidebar-sub {
    font-size: 0.78rem;
    color: var(--muted);
    margin-bottom: 16px;
}

/* Pestanas */
.stTabs [data-baseweb="tab-list"] {
    gap: 6px;
    border-bottom: 1px solid var(--border);
    margin-bottom: 14px;
}
.stTabs [data-baseweb="tab"] {
    background: transparent;
    color: var(--muted);
    font-weight: 600;
    padding: 8px 18px;
    border-radius: 10px 10px 0 0;
}
.stTabs [aria-selected="true"] {
    color: #F8FAFC;
    background: rgba(34, 211, 238, 0.08);
}
.stTabs [data-baseweb="tab-highlight"] {
    background-color: var(--cyan);
}
</style>
"""


def obtener_jugadores() -> list[dict]:
    respuesta = requests.get(f"{API_URL}/jugadores", timeout=TIMEOUT)
    respuesta.raise_for_status()
    return respuesta.json()


def obtener_perfil(jugador_id: int) -> dict:
    respuesta = requests.get(f"{API_URL}/jugadores/{jugador_id}/perfil", timeout=TIMEOUT)
    respuesta.raise_for_status()
    return respuesta.json()


def obtener_partidos() -> list[dict]:
    respuesta = requests.get(f"{API_URL}/partidos", timeout=TIMEOUT)
    respuesta.raise_for_status()
    return respuesta.json()


def obtener_estadisticas_jugador(jugador_id: int) -> list[dict]:
    respuesta = requests.get(f"{API_URL}/jugadores/{jugador_id}/estadisticas", timeout=TIMEOUT)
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
    if not respuesta.content:
        return True, None
    return True, respuesta.json()


def guardar_aviso(clave: str, tipo: str, mensaje: str) -> None:
    st.session_state[f"aviso_{clave}"] = (tipo, mensaje)


def mostrar_aviso(clave: str) -> None:
    aviso = st.session_state.pop(f"aviso_{clave}", None)
    if aviso:
        tipo, mensaje = aviso
        getattr(st, tipo)(mensaje)


def panel(titulo: str, subtitulo: str) -> None:
    st.markdown(
        f'<div class="panel-title">{titulo}</div>'
        f'<div class="panel-sub">{subtitulo}</div>',
        unsafe_allow_html=True,
    )


def dibujar_cabecera() -> None:
    st.markdown(
        '<div class="topbar">'
        '<div class="brand">'
        '<div class="brand-mark">⚽</div>'
        '<div>'
        '<div class="brand-title">PERFORMANCE ANALYTICS</div>'
        '<div class="brand-sub">Perfil de rendimiento de futbolistas</div>'
        '</div>'
        '</div>'
        '<div class="topbar-tag">API conectada</div>'
        '</div>',
        unsafe_allow_html=True,
    )


def dibujar_ficha_jugador(jugador: dict) -> None:
    nombre = html.escape(str(jugador["nombre"]))
    equipo = html.escape(str(jugador["equipo"]))
    posicion = html.escape(str(jugador["posicion"]))
    dorsal = html.escape(str(jugador["dorsal"]))
    st.markdown(
        f'<div class="player-hero">'
        f'<div class="player-name">{nombre}</div>'
        f'<div class="chips">'
        f'<span class="chip"><strong>Equipo</strong> · {equipo}</span>'
        f'<span class="chip"><strong>Posición</strong> · {posicion}</span>'
        f'<span class="chip"><strong>Dorsal</strong> · {dorsal}</span>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


def dibujar_kpis(perfil: dict) -> None:
    totales = perfil["totales"]
    tarjetas = [
        ("Partidos jugados", perfil["partidos_jugados"], "", "partidos", "cyan"),
        ("Minutos", totales["minutos"], "min", "minutos", "green"),
        ("Goles", totales["goles"], "", "goles", "cyan"),
        ("Asistencias", totales["asistencias"], "", "asistencias", "green"),
        ("Pases completados", totales["pases_completados"], "", "pases", "cyan"),
    ]
    html_tarjetas = []
    for etiqueta, valor, unidad, icono, color in tarjetas:
        unidad_html = f'<span class="kpi-unit">{unidad}</span>' if unidad else ""
        html_tarjetas.append(
            f'<div class="kpi-card {color}">'
            f'<div class="kpi-head">'
            f'<div class="kpi-icon">{ICONOS[icono]}</div>'
            f'<div class="kpi-label">{etiqueta}</div>'
            f'</div>'
            f'<div class="kpi-value">{valor}{unidad_html}</div>'
            f'</div>'
        )
    st.markdown(
        f'<div class="kpi-grid">{"".join(html_tarjetas)}</div>',
        unsafe_allow_html=True,
    )


def grafico_radar(radar: dict) -> go.Figure:
    ejes = list(ETIQUETAS_RADAR.keys())
    etiquetas = [ETIQUETAS_RADAR[eje] for eje in ejes]
    valores = [radar[eje] for eje in ejes]

    # Cerrar el poligono repitiendo el primer valor.
    etiquetas_cerradas = etiquetas + [etiquetas[0]]
    valores_cerrados = valores + [valores[0]]

    figura = go.Figure(
        data=[
            go.Scatterpolar(
                r=valores_cerrados,
                theta=etiquetas_cerradas,
                fill="toself",
                name="Perfil",
                line=dict(color="#22C55E", width=2.5),
                marker=dict(color="#22D3EE", size=6),
                fillcolor="rgba(34, 197, 94, 0.22)",
                hovertemplate="%{theta}: %{r:.1f}<extra></extra>",
            )
        ]
    )
    figura.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#CBD5E1", family="sans-serif"),
        polar=dict(
            bgcolor="rgba(11, 18, 32, 0.75)",
            radialaxis=dict(
                visible=True,
                range=[0, 100],
                gridcolor="#1E293B",
                linecolor="#334155",
                tickfont=dict(color="#94A3B8", size=10),
                tickvals=[0, 20, 40, 60, 80, 100],
            ),
            angularaxis=dict(
                gridcolor="#1E293B",
                linecolor="#334155",
                tickfont=dict(color="#E2E8F0", size=12),
            ),
        ),
        showlegend=False,
        margin=dict(l=50, r=50, t=30, b=30),
        height=420,
    )
    return figura


def dibujar_barras_ejes(radar: dict) -> None:
    filas = []
    for indice, (eje, etiqueta) in enumerate(ETIQUETAS_RADAR.items()):
        valor = radar[eje]
        ancho = max(0.0, min(valor, 100.0))
        color = "green" if indice % 2 else ""
        clase_valor = "axis-val green" if color else "axis-val"
        clase_fill = "axis-fill green" if color else "axis-fill"
        filas.append(
            f'<div class="axis-item">'
            f'<div class="axis-head">'
            f'<span>{etiqueta}</span>'
            f'<span class="{clase_valor}">{valor:.1f}</span>'
            f'</div>'
            f'<div class="axis-track">'
            f'<div class="{clase_fill}" style="width: {ancho:.1f}%"></div>'
            f'</div>'
            f'</div>'
        )
    st.markdown("".join(filas), unsafe_allow_html=True)


def dibujar_totales(totales: dict) -> None:
    items = []
    for campo, etiqueta in ETIQUETAS_TOTALES.items():
        items.append(
            f'<div class="total-item">'
            f'<div class="total-label">{etiqueta}</div>'
            f'<div class="total-value">{totales[campo]}</div>'
            f'</div>'
        )
    st.markdown(f'<div class="totales-grid">{"".join(items)}</div>', unsafe_allow_html=True)


def seccion_perfil(jugadores: list[dict]) -> None:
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

    dibujar_ficha_jugador(jugador)
    dibujar_kpis(perfil)

    if partidos_jugados == 0:
        st.info("Este jugador todavía no tiene estadísticas registradas.")

    izquierda, derecha = st.columns([3, 2], gap="large")

    with izquierda:
        with st.container(border=True):
            panel("Radar de rendimiento", "Fortalezas y debilidades sobre 100")
            st.plotly_chart(
                grafico_radar(radar),
                width="stretch",
                config={"displayModeBar": False},
            )

    with derecha:
        with st.container(border=True):
            panel("Puntuación por eje", "Valor de cada dimensión del radar")
            st.markdown('<div style="height: 6px"></div>', unsafe_allow_html=True)
            dibujar_barras_ejes(radar)
            # Aire al final para que la ultima barra no quede pegada al borde del panel.
            st.markdown('<div style="height: 14px"></div>', unsafe_allow_html=True)

    with st.container(border=True):
        panel("Totales acumulados", "Suma de las estadísticas de todos sus partidos")
        dibujar_totales(totales)


def seccion_jugadores(jugadores: list[dict]) -> None:
    mostrar_aviso("jugadores")

    with st.container(border=True):
        panel("Jugadores registrados", "Listado actual de la API")
        if jugadores:
            st.dataframe(
                [
                    {
                        "ID": j["id"],
                        "Nombre": j["nombre"],
                        "Dorsal": j["dorsal"],
                        "Posición": j["posicion"],
                        "Equipo": j["equipo"],
                    }
                    for j in jugadores
                ],
                hide_index=True,
                width="stretch",
            )
        else:
            st.caption("Todavía no hay jugadores.")

    columna_crear, columna_editar = st.columns(2, gap="large")

    with columna_crear:
        with st.container(border=True):
            panel("Nuevo jugador", "Se guarda con POST /jugadores")
            with st.form("form_crear_jugador", clear_on_submit=True):
                nombre = st.text_input("Nombre")
                dorsal = st.number_input("Dorsal", min_value=1, step=1, value=1)
                posicion = st.text_input("Posición")
                equipo = st.text_input("Equipo")
                crear = st.form_submit_button("Crear jugador", width="stretch")
            if crear:
                if not nombre.strip() or not posicion.strip() or not equipo.strip():
                    st.warning("Completa nombre, posición y equipo.")
                else:
                    ok, _ = llamar_api(
                        "POST",
                        "/jugadores",
                        {
                            "nombre": nombre.strip(),
                            "dorsal": int(dorsal),
                            "posicion": posicion.strip(),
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
                    posicion = st.text_input("Posición", value=jugador["posicion"])
                    equipo = st.text_input("Equipo", value=jugador["equipo"])
                    guardar = st.form_submit_button("Guardar cambios", width="stretch")

                if guardar:
                    if not nombre.strip() or not posicion.strip() or not equipo.strip():
                        st.warning("Completa nombre, posición y equipo.")
                    else:
                        ok, _ = llamar_api(
                            "PUT",
                            f"/jugadores/{jugador['id']}",
                            {
                                "nombre": nombre.strip(),
                                "dorsal": int(dorsal),
                                "posicion": posicion.strip(),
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


def seccion_partidos(partidos: list[dict]) -> None:
    mostrar_aviso("partidos")

    with st.container(border=True):
        panel("Partidos registrados", "Listado actual de la API")
        if partidos:
            st.dataframe(
                [
                    {
                        "ID": p["id"],
                        "Jornada": p["jornada"],
                        "Rival": p["equipo_rival"],
                        "Fecha": p["fecha"],
                        "Goles a favor": p["goles_a_favor"],
                        "Goles en contra": p["goles_en_contra"],
                    }
                    for p in partidos
                ],
                hide_index=True,
                width="stretch",
            )
        else:
            st.caption("Todavía no hay partidos.")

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


def seccion_estadisticas(jugadores: list[dict], partidos: list[dict]) -> None:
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

    try:
        filas = obtener_estadisticas_jugador(jugador["id"])
    except requests.RequestException as error:
        st.error(f"No se han podido cargar las estadísticas del jugador.\n\nDetalle: {error}")
        return

    existente = next((f for f in filas if f["partido_id"] == partido["id"]), None)
    ruta = f"/partidos/{partido['id']}/{jugador['id']}/estadisticas"

    with st.container(border=True):
        if existente:
            panel("Editar estadísticas", "Ya existen para este partido: se guardan con PUT")
        else:
            panel("Registrar estadísticas", "Todavía no existen para este partido: se guardan con POST")

        with st.form(f"form_estadisticas_{jugador['id']}_{partido['id']}"):
            valores = {}
            campos = list(ETIQUETAS_TOTALES.items())
            for inicio in range(0, len(campos), 3):
                columnas = st.columns(3, gap="large")
                for columna, (campo, etiqueta) in zip(columnas, campos[inicio : inicio + 3]):
                    with columna:
                        valores[campo] = st.number_input(
                            etiqueta,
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


def main() -> None:
    st.set_page_config(page_title="Perfil de jugadores", page_icon="⚽", layout="wide")
    st.markdown(CSS, unsafe_allow_html=True)

    dibujar_cabecera()

    try:
        jugadores = obtener_jugadores()
        partidos = obtener_partidos()
    except requests.RequestException as error:
        st.error(
            "No se ha podido conectar con la API. "
            f"Arranca el backend con `uvicorn main:app --reload`.\n\nDetalle: {error}"
        )
        st.stop()

    pestanas = st.tabs(["Perfil", "Jugadores", "Partidos", "Estadísticas"])

    with pestanas[0]:
        seccion_perfil(jugadores)
    with pestanas[1]:
        seccion_jugadores(jugadores)
    with pestanas[2]:
        seccion_partidos(partidos)
    with pestanas[3]:
        seccion_estadisticas(jugadores, partidos)

    st.caption(f"API: {API_URL}")


if __name__ == "__main__":
    main()
