-- Creación de tablas (PostgreSQL)

CREATE TABLE IF NOT EXISTS partidos (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    jornada INTEGER NOT NULL,
    equipo_rival TEXT NOT NULL,
    fecha DATE NOT NULL,
    goles_a_favor INTEGER NOT NULL DEFAULT 0,
    goles_en_contra INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS jugadores (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    nombre TEXT NOT NULL,
    dorsal INTEGER NOT NULL,
    posicion TEXT NOT NULL,
    equipo TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS estadisticas (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    jugador_id INTEGER NOT NULL REFERENCES jugadores(id) ON DELETE CASCADE,
    partido_id INTEGER NOT NULL REFERENCES partidos(id) ON DELETE CASCADE,
    minutos INTEGER NOT NULL DEFAULT 0,
    tiros_totales INTEGER NOT NULL DEFAULT 0,
    tiros_puerta INTEGER NOT NULL DEFAULT 0,
    pases_totales INTEGER NOT NULL DEFAULT 0,
    pases_completados INTEGER NOT NULL DEFAULT 0,
    pases_interceptados INTEGER NOT NULL DEFAULT 0,
    perdidas INTEGER NOT NULL DEFAULT 0,
    recuperaciones INTEGER NOT NULL DEFAULT 0,
    regates_intentados INTEGER NOT NULL DEFAULT 0,
    regates_exitosos INTEGER NOT NULL DEFAULT 0,
    goles INTEGER NOT NULL DEFAULT 0,
    asistencias INTEGER NOT NULL DEFAULT 0,
    CONSTRAINT uq_estadisticas_jugador_partido UNIQUE (jugador_id, partido_id)
);

CREATE TABLE IF NOT EXISTS estadisticas_porteros (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    jugador_id INTEGER NOT NULL REFERENCES jugadores(id) ON DELETE CASCADE,
    partido_id INTEGER NOT NULL REFERENCES partidos(id) ON DELETE CASCADE,
    minutos INTEGER NOT NULL DEFAULT 0,
    paradas INTEGER NOT NULL DEFAULT 0,
    goles_encajados INTEGER NOT NULL DEFAULT 0,
    pases_totales INTEGER NOT NULL DEFAULT 0,
    pases_completados INTEGER NOT NULL DEFAULT 0,
    CONSTRAINT uq_estadisticas_porteros_jugador_partido UNIQUE (jugador_id, partido_id)
);

CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    usuario TEXT NOT NULL,
    email TEXT NOT NULL,
    password_hash TEXT NOT NULL,
    creado_en TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT uq_usuarios_usuario UNIQUE(usuario),
    CONSTRAINT uq_usuarios_email UNIQUE(email)
);