# API de Estadísticas de Futbolistas

API REST para registrar el rendimiento de futbolistas en categorías bajas de fútbol, con un
dashboard web que muestra el **perfil de cada jugador** y un **radar de fortalezas y debilidades**.
Incluye perfiles específicos para jugadores de campo y para **porteros**.

El backend hace todos los cálculos; el dashboard solo consume la API y dibuja los resultados.

![Dashboard Streamlit](docs/dashboard.png)

## Stack

| Pieza | Tecnología |
| --- | --- |
| Lenguaje | Python 3.14 |
| API | FastAPI + Pydantic |
| Base de datos | PostgreSQL (Neon) con `psycopg` 3, sin ORM |
| Configuración | `python-dotenv` (archivo `.env`) |
| Dashboard | Streamlit + Plotly |
| Cliente HTTP | requests |

## Funcionalidades

- **Catálogo de posiciones**: `GET /posiciones` devuelve las posiciones válidas con su etiqueta y
  familia (`portero`, `defensa`, `medio`, `delantero`).
- **Jugadores**: CRUD completo (`nombre`, `dorsal`, `posicion`, `equipo`). La posición se valida
  contra el catálogo al crear o modificar un jugador.
- **Partidos**: CRUD completo (`jornada`, `equipo_rival`, `fecha`, `goles_a_favor`,
  `goles_en_contra`).
- **Estadísticas de campo**: CRUD de las estadísticas de un jugador en un partido (12 campos,
  únicos por jugador y partido) y consulta de todas las de un jugador.
- **Estadísticas de portero**: CRUD de las estadísticas propias de un portero en un partido
  (`minutos`, `paradas`, `goles_encajados`, `pases_totales`, `pases_completados`) y consulta de
  todas las de un jugador.
- **Perfil del jugador** (`GET /jugadores/{id}/perfil`): partidos jugados, totales acumulados y
  radar. Devuelve el perfil de campo (radar de 6 ejes) o el de portero (radar de 5 ejes) según la
  posición del jugador.
- **Dashboard Streamlit**: buscador por nombre, equipo o dorsal, tarjetas de totales, radar
  Plotly, puntuación por eje, navegación lateral derecha entre vistas y formularios agrupados por
  eje del radar. Las peticiones de lectura se cachean y solo se piden los datos de la vista activa.
- **Gestión desde el dashboard**: vistas para crear, editar y eliminar jugadores, partidos y
  estadísticas sin salir de la aplicación.

## Estructura del proyecto

```
API-Estadisticas-Futbolistas/
├── main.py                 # Aplicación FastAPI, registro de routers y creación de tablas
├── .env                    # DATABASE_URL de Neon (ignorado por git)
├── database/
│   ├── conexion.py         # Conexión a PostgreSQL y crear_tablas()
│   └── consultas.sql       # Esquema PostgreSQL de las tablas
├── routers/
│   ├── jugadores.py        # CRUD de jugadores + estadísticas + perfil
│   ├── partidos.py         # CRUD de partidos
│   ├── posiciones.py       # Catálogo de posiciones
│   └── estadisticas.py     # Alta, edición y borrado de estadísticas de campo y portero
├── schemas/                # Modelos Pydantic de entrada y salida
│   ├── jugador.py
│   ├── partido.py
│   ├── estadistica.py
│   └── perfil.py
├── services/
│   ├── analisis.py         # Cálculos puros: totales, porcentajes, radar y perfil
│   └── posiciones.py       # Catálogo de posiciones y utilidades de familia
├── dashboard/
│   ├── app.py              # Punto de entrada, navegación y carga de datos por vista
│   ├── configuracion.py    # URL de la API, etiquetas, grupos e iconos
│   ├── estilos.py          # CSS del dashboard
│   ├── api.py              # Cliente HTTP y caché de lectura
│   ├── componentes.py      # Componentes visuales reutilizables
│   ├── posiciones.py       # Utilidades de posiciones en el dashboard
│   └── vistas/
│       ├── perfil.py
│       ├── jugadores.py
│       ├── partidos.py
│       └── estadisticas.py
├── .streamlit/
│   └── config.toml         # Tema oscuro del dashboard
├── docs/
│   └── dashboard.png       # Captura del dashboard
└── requirements.txt
```

## Instalación y arranque

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

> En Windows: `py -3.14 -m venv venv` y `.\venv\Scripts\Activate.ps1`.

**1. Configura la conexión a Neon**

Crea un archivo `.env` en la raíz del proyecto con la cadena de conexión de tu proyecto de Neon:

```dotenv
DATABASE_URL=postgresql://usuario:password@host.neon.tech/neondb?sslmode=require
```

`.env` está en `.gitignore`, así que no se sube al repositorio. `database/conexion.py` carga esa
variable al importar el módulo.

**2. API** (crea las tablas en Neon al arrancar si no existen):

```bash
uvicorn main:app --reload
```

- API: http://127.0.0.1:8000
- Documentación interactiva (Swagger): http://127.0.0.1:8000/docs

**3. Dashboard** (en otra terminal, con la API en marcha):

```bash
streamlit run dashboard/app.py
```

- Dashboard: http://localhost:8501

El dashboard usa `http://127.0.0.1:8000` por defecto; se puede cambiar con la variable de
entorno `API_URL`.

## Base de datos

El esquema está en `database/consultas.sql` y se aplica al arrancar la API desde `crear_tablas()`.
Las sentencias usan `CREATE TABLE IF NOT EXISTS`, por lo que se ejecutan en cada arranque sin
borrar los datos existentes.

| Tabla | Contenido |
| --- | --- |
| `jugadores` | `nombre`, `dorsal`, `posicion` y `equipo` |
| `partidos` | `jornada`, `equipo_rival`, `fecha` y marcador |
| `estadisticas` | 12 campos de campo por jugador y partido |
| `estadisticas_porteros` | 5 campos de portero por jugador y partido |

`estadisticas` y `estadisticas_porteros` tienen claves foráneas a `jugadores` y `partidos` con
`ON DELETE CASCADE`, además de una restricción `UNIQUE (jugador_id, partido_id)`: al borrar un
jugador o un partido se eliminan sus estadísticas, y no se puede repetir la misma pareja
jugador-partido.

## Endpoints

| Método | Ruta | Descripción |
| --- | --- | --- |
| GET | `/` | Comprobación de que la API está en marcha |
| GET | `/posiciones` | Catálogo de posiciones válidas |
| POST | `/jugadores` | Crear jugador |
| GET | `/jugadores` | Listar jugadores |
| GET | `/jugadores/{jugador_id}` | Obtener un jugador |
| PUT | `/jugadores/{jugador_id}` | Modificar un jugador |
| DELETE | `/jugadores/{jugador_id}` | Eliminar un jugador |
| GET | `/jugadores/{jugador_id}/estadisticas` | Estadísticas de campo por partido de un jugador |
| GET | `/jugadores/{jugador_id}/estadisticas_porteros` | Estadísticas de portero por partido de un jugador |
| GET | `/jugadores/{jugador_id}/perfil` | Perfil con totales y radar (campo o portero) |
| POST | `/partidos` | Crear partido |
| GET | `/partidos` | Listar partidos (filtro opcional `?jornada=`) |
| GET | `/partidos/{partido_id}` | Obtener un partido |
| PUT | `/partidos/{partido_id}` | Modificar un partido |
| DELETE | `/partidos/{partido_id}` | Eliminar un partido |
| POST | `/partidos/{partido_id}/{jugador_id}/estadisticas` | Registrar estadísticas de campo de un jugador en un partido |
| PUT | `/partidos/{partido_id}/{jugador_id}/estadisticas` | Editar estadísticas de campo de un jugador en un partido |
| DELETE | `/partidos/{partido_id}/{jugador_id}/estadisticas` | Borrar estadísticas de campo de un jugador en un partido |
| POST | `/partidos/{partido_id}/{jugador_id}/estadisticas_porteros` | Registrar estadísticas de portero en un partido |
| PUT | `/partidos/{partido_id}/{jugador_id}/estadisticas_porteros` | Editar estadísticas de portero en un partido |
| DELETE | `/partidos/{partido_id}/{jugador_id}/estadisticas_porteros` | Borrar estadísticas de portero en un partido |

Los datos se pueden gestionar desde las vistas del dashboard o, si se prefiere, desde **`/docs`**:
primero el jugador, después el partido y por último sus estadísticas.

## Ejemplo: perfil de un jugador de campo

`GET /jugadores/1/perfil`

```json
{
  "jugador_id": 1,
  "partidos_jugados": 2,
  "totales": {
    "minutos": 150,
    "tiros_totales": 7,
    "tiros_puerta": 3,
    "pases_totales": 60,
    "pases_completados": 50,
    "pases_interceptados": 3,
    "perdidas": 0,
    "recuperaciones": 7,
    "regates_intentados": 6,
    "regates_exitosos": 4,
    "goles": 1,
    "asistencias": 1
  },
  "radar": {
    "pase": 83.33,
    "regate": 66.67,
    "tiro": 42.86,
    "defensa": 60.0,
    "participacion": 93.8,
    "eficacia": 100.0
  }
}
```

## Ejemplo: perfil de un portero

`GET /jugadores/2/perfil`

```json
{
  "jugador_id": 2,
  "partidos_jugados": 3,
  "totales": {
    "minutos": 270,
    "paradas": 9,
    "goles_encajados": 2,
    "pases_totales": 75,
    "pases_completados": 56
  },
  "radar": {
    "pase": 74.67,
    "seguridad": 81.82,
    "paradas": 75.0,
    "participacion": 100.0,
    "porteria_cero": 66.7
  }
}
```

## Cómo se calcula el radar

Todo vive en `services/analisis.py` como funciones puras (reciben listas de diccionarios y no
tocan la base de datos). Los ejes se devuelven en una escala de **0 a 100**.

### Jugadores de campo (6 ejes)

| Eje | Fórmula base | Tipo |
| --- | --- | --- |
| `pase` | `pases_completados / pases_totales × 100` | porcentaje directo |
| `regate` | `regates_exitosos / regates_intentados × 100` | porcentaje directo |
| `tiro` | `tiros_puerta / tiros_totales × 100` | porcentaje directo |
| `defensa` | `(recuperaciones + pases_interceptados) × 90 / minutos` | por 90 minutos |
| `participacion` | `minutos / partidos_jugados` | media por partido |
| `eficacia` | `(goles + asistencias) × 90 / minutos` | por 90 minutos |

Las tres métricas por 90 minutos y la participación se escalan contra un **tope según la posición**
del jugador: `min(valor, tope) / tope × 100` (recorta en 100).

| Posición | `defensa` | `participacion` | `eficacia` |
| --- | --- | --- | --- |
| `defensa` | 14 | 90 | 0.2 |
| `medio` | 10 | 80 | 0.5 |
| `delantero` | 5 | 75 | 1.2 |

Si la posición no coincide con ninguna de las tres, se usan los topes de `medio` como valor por
defecto.

### Porteros (5 ejes)

| Eje | Fórmula base | Tipo |
| --- | --- | --- |
| `paradas` | `paradas × 90 / minutos` | por 90 minutos, tope 4 |
| `seguridad` | `paradas / (paradas + goles_encajados) × 100` | porcentaje directo |
| `porteria_cero` | `partidos con 0 goles encajados / partidos_jugados × 100` | porcentaje directo |
| `participacion` | `minutos / partidos_jugados` | media por partido, tope 90 |
| `pase` | `pases_completados / pases_totales × 100` | porcentaje directo |

Los porcentajes directos se redondean a 2 decimales y los valores escalados a 1 decimal
(`porteria_cero` también se redondea a 1 decimal). Todas las divisiones están protegidas: si el
denominador es 0 el resultado es 0.

## Roadmap

- [ ] Eventos por partido (pases, tiros, recuperaciones con coordenadas) y heatmap en el dashboard — aparcado en la rama `feature/eventos`.
- [ ] Tests automáticos de `services/analisis.py` y de los endpoints de gestión.
