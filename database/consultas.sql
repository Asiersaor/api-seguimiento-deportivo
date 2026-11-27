-- Creacion de tabla

CREATE TABLE IF NOT EXISTS partidos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    jornada TEXT NOT NULL,
    equipo_rival TEXT NOT NULL,
    fecha TEXT NOT NULL,
    goles_a_favor INTEGER NOT NULL,
    goles_en_contra INTEGER NOT NULL
);

