# Configuración y constantes compartidas del dashboard.

import os

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")
TIMEOUT = 5

VISTAS = ("Perfil", "Jugadores", "Partidos", "Estadísticas")

ETIQUETAS_TOTALES = {
    "minutos": "Minutos",
    "tiros_totales": "Tiros totales",
    "tiros_puerta": "Tiros a puerta",
    "pases_totales": "Pases totales",
    "pases_completados": "Pases completados",
    "pases_interceptados": "Pases interceptados",
    "perdidas": "Pérdidas",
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

ETIQUETAS_TOTALES_PORTERO = {
    "minutos": "Minutos",
    "paradas": "Paradas",
    "goles_encajados": "Goles encajados",
    "pases_totales": "Pases totales",
    "pases_completados": "Pases completados",
}

ETIQUETAS_RADAR_PORTERO = {
    "paradas": "Paradas",
    "seguridad": "Seguridad",
    "porteria_cero": "Portería a cero",
    "participacion": "Participación",
    "pase": "Pase",
}

# Cada grupo del formulario de estadísticas ocupa una fila: los campos que
# alimentan un mismo eje del radar van juntos.
GRUPOS_ESTADISTICAS = (
    ("Pase", ("pases_totales", "pases_completados")),
    ("Regate", ("regates_intentados", "regates_exitosos", "perdidas")),
    ("Tiro", ("tiros_totales", "tiros_puerta")),
    ("Defensa", ("recuperaciones", "pases_interceptados")),
    ("Participación", ("minutos",)),
    ("Eficacia", ("goles", "asistencias")),
)

GRUPOS_ESTADISTICAS_PORTERO = (
    ("Participación", ("minutos",)),
    ("Paradas", ("paradas",)),
    ("Goles encajados", ("goles_encajados",)),
    ("Pase", ("pases_totales", "pases_completados")),
)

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
    "paradas": (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round"><path d="M18 11V6a2 2 0 0 0-4 0v1"/>'
        '<path d="M14 10V4a2 2 0 0 0-4 0v2"/><path d="M10 10.5V6a2 2 0 0 0-4 0v8"/>'
        '<path d="M18 8a2 2 0 1 1 4 0v6a8 8 0 0 1-8 8h-2c-2.8 0-4.5-.86-5.99-2.34'
        'l-3.6-3.6a2 2 0 0 1 2.83-2.82L7 15"/></svg>'
    ),
    "goles_encajados": (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round"><path d="M20 13c0 5-3.5 7.5-7.66 '
        '8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 '
        '6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/></svg>'
    ),
}
