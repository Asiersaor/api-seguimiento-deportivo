# Componentes visuales reutilizables del dashboard.

import html

import plotly.graph_objects as go
import streamlit as st

from configuracion import ICONOS
from posiciones import etiqueta_posicion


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


def dibujar_ficha_jugador(jugador: dict, posiciones: list[dict]) -> None:
    nombre = html.escape(str(jugador["nombre"]))
    equipo = html.escape(str(jugador["equipo"]))
    posicion = html.escape(etiqueta_posicion(str(jugador["posicion"]), posiciones))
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


def es_perfil_portero(perfil: dict) -> bool:
    return "seguridad" in perfil["radar"]


def dibujar_kpis(perfil: dict) -> None:
    totales = perfil["totales"]
    if es_perfil_portero(perfil):
        tarjetas = [
            ("Partidos jugados", perfil["partidos_jugados"], "", "partidos", "cyan"),
            ("Minutos", totales["minutos"], "min", "minutos", "green"),
            ("Paradas", totales["paradas"], "", "paradas", "cyan"),
            ("Goles encajados", totales["goles_encajados"], "", "goles_encajados", "green"),
            ("Pases completados", totales["pases_completados"], "", "pases", "cyan"),
        ]
    else:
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


def grafico_radar(radar: dict, etiquetas_radar: dict[str, str]) -> go.Figure:
    ejes = list(etiquetas_radar.keys())
    etiquetas = [etiquetas_radar[eje] for eje in ejes]
    valores = [radar[eje] for eje in ejes]

    # Cerrar el polígono repitiendo el primer valor.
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


def dibujar_barras_ejes(radar: dict, etiquetas_radar: dict[str, str]) -> None:
    filas = []
    for indice, (eje, etiqueta) in enumerate(etiquetas_radar.items()):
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


def dibujar_totales(totales: dict, etiquetas_totales: dict[str, str]) -> None:
    items = []
    for campo, etiqueta in etiquetas_totales.items():
        items.append(
            f'<div class="total-item">'
            f'<div class="total-label">{etiqueta}</div>'
            f'<div class="total-value">{totales[campo]}</div>'
            f'</div>'
        )
    st.markdown(f'<div class="totales-grid">{"".join(items)}</div>', unsafe_allow_html=True)
