-- Creacion de tabla

CREATE TABLE IF NOT EXISTS partidos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    jornada TEXT NOT NULL,
    equipo_rival TEXT NOT NULL,
    fecha TEXT NOT NULL,
    goles_a_favor INTEGER NOT NULL,
    goles_en_contra INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS jugadores(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    dorsal INTEGER NOT NULL,
    posicion TEXT NOT NULL,
    equipo TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS estadisticas(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    jugador_id INTEGER NOT NULL,
    partido_id INTEGER NOT NULL,
    minutos INTEGER NOT NULL,
    tiros_totales INTEGER NOT NULL,
    tiros_puerta INTEGER NOT NULL,
    pases_totales INTEGER NOT NULL,
    pases_completados INTEGER NOT NULL,
    pases_interceptados INTEGER NOT NULL,
    perdidas INTEGER NOT NULL,
    recuperaciones INTEGER NOT NULL,
    regates_intentados INTEGER NOT NULL,
    regates_exitosos INTEGER NOT NULL,
    goles INTEGER NOT NULL,
    asistencias INTEGER NOT NULL,
    UNIQUE(jugador_id, partido_id)
);

CREATE TABLE IF NOT EXISTS eventos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    partido_id INTEGER NOT NULL,
    jugador_id INTEGER NOT NULL,
    tipo TEXT NOT NULL,
    minuto INTEGER NOT NULL,
    x REAL NOT NULL,
    y REAL NOT NULL,
    exito BOOLEAN NOT NULL
);