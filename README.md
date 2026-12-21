# API de Estadísticas de Futbolistas

API REST para registrar el rendimiento de futbolistas en categorías bajas de fútbol, con un
dashboard web que muestra el **perfil de cada jugador** y un **radar de fortalezas y debilidades**.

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

- **Jugadores**: CRUD completo (`nombre`, `dorsal`, `posicion`, `equipo`).
- **Partidos**: CRUD completo (`jornada`, `equipo_rival`, `fecha`, `goles_a_favor`, `goles_en_contra`).
- **Estadísticas**: CRUD de las estadísticas de un jugador en un partido (12 campos, únicos por jugador y partido) y consulta de todas las de un jugador.
- **Perfil del jugador** (`GET /jugadores/{id}/perfil`): partidos jugados, totales acumulados y radar de 6 ejes.
- **Dashboard Streamlit**: buscador por nombre, equipo o dorsal, tarjetas de totales, radar Plotly y puntuación por eje.
- **Gestión desde el dashboard**: pestañas para crear, editar y eliminar jugadores, partidos y estadísticas sin salir de la aplicación.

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
│   └── estadisticas.py     # Alta, edición y borrado de estadísticas
├── schemas/                # Modelos Pydantic de entrada y salida
│   ├── jugador.py
│   ├── partido.py
│   ├── estadistica.py
│   └── perfil.py
├── services/
│   └── analisis.py         # Cálculos puros: totales, porcentajes, radar y perfil
├── dashboard/
│   └── app.py              # Aplicación Streamlit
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
| `estadisticas` | 12 campos por jugador y partido |

`estadisticas` tiene claves foráneas a `jugadores` y `partidos` con `ON DELETE CASCADE`, además de
una restricción `UNIQUE (jugador_id, partido_id)`: al borrar un jugador o un partido se eliminan
sus estadísticas, y no se puede repetir la misma pareja jugador-partido.

## Endpoints

| Método | Ruta | Descripción |
| --- | --- | --- |
| GET | `/` | Comprobación de que la API está en marcha |
| POST | `/jugadores` | Crear jugador |
| GET | `/jugadores` | Listar jugadores |
| GET | `/jugadores/{jugador_id}` | Obtener un jugador |
| PUT | `/jugadores/{jugador_id}` | Modificar un jugador |
| DELETE | `/jugadores/{jugador_id}` | Eliminar un jugador |
| GET | `/jugadores/{jugador_id}/estadisticas` | Estadísticas por partido de un jugador |
| GET | `/jugadores/{jugador_id}/perfil` | Perfil con totales y radar |
| POST | `/partidos` | Crear partido |
| GET | `/partidos` | Listar partidos (filtro opcional `?jornada=`) |
| GET | `/partidos/{partido_id}` | Obtener un partido |
| PUT | `/partidos/{partido_id}` | Modificar un partido |
| DELETE | `/partidos/{partido_id}` | Eliminar un partido |
| POST | `/partidos/{partido_id}/{jugador_id}/estadisticas` | Registrar estadísticas de un jugador en un partido |
| PUT | `/partidos/{partido_id}/{jugador_id}/estadisticas` | Editar estadísticas de un jugador en un partido |
| DELETE | `/partidos/{partido_id}/{jugador_id}/estadisticas` | Borrar estadísticas de un jugador en un partido |

Los datos se pueden gestionar desde las pestañas del dashboard o, si se prefiere, desde **`/docs`**:
primero el jugador, después el partido y por último sus estadísticas.

## Ejemplo: perfil de un jugador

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

## Cómo se calcula el radar

Todo vive en `services/analisis.py` como funciones puras (reciben listas de diccionarios y no
tocan la base de datos). Los 6 ejes se devuelven en una escala de **0 a 100**:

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

Si la posición no coincide con ninguna de las tres (por ejemplo `"Extremo Izquierdo"`), se usan
los topes de `medio` como valor por defecto. Todas las divisiones están protegidas: si el
denominador es 0 el resultado es 0.

## Roadmap

- [ ] Eventos por partido (pases, tiros, recuperaciones con coordenadas) y heatmap en el dashboard — aparcado en la rama `feature/eventos`.
- [ ] Tests automáticos de `services/analisis.py` y de los endpoints de gestión.
