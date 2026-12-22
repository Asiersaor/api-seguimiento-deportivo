# Utilidades para consultar y comparar posiciones del catálogo.

import unicodedata


def normalizar(texto: str) -> str:
    """Pasa el texto a minúsculas y sin acentos para comparar búsquedas."""
    sin_acentos = (
        unicodedata.normalize("NFKD", str(texto)).encode("ascii", "ignore").decode("ascii")
    )
    return sin_acentos.lower().strip()


def clave_posicion(texto: str) -> str:
    return " ".join(normalizar(texto).split())


def buscar_posicion(posicion: str, posiciones: list[dict]) -> dict | None:
    """Busca una posición en el catálogo ignorando mayúsculas, acentos y espacios."""
    clave = clave_posicion(posicion)
    for opcion in posiciones:
        if clave in (clave_posicion(opcion["valor"]), clave_posicion(opcion["etiqueta"])):
            return opcion
    return None


def etiqueta_posicion(posicion: str, posiciones: list[dict]) -> str:
    encontrada = buscar_posicion(posicion, posiciones)
    return encontrada["etiqueta"] if encontrada else str(posicion)


def es_portero(posicion: str, posiciones: list[dict]) -> bool:
    encontrada = buscar_posicion(posicion, posiciones)
    return bool(encontrada and encontrada["familia"] == "portero")


def opciones_posiciones(
    posiciones: list[dict], actual: str | None = None
) -> tuple[list[str], dict[str, str], int]:
    """Devuelve etiquetas para el selectbox, mapa etiqueta -> valor e índice preseleccionado."""
    etiquetas = [p["etiqueta"] for p in posiciones]
    valores = {p["etiqueta"]: p["valor"] for p in posiciones}
    indice = 0
    if actual is not None:
        encontrada = buscar_posicion(actual, posiciones)
        if encontrada:
            indice = [p["valor"] for p in posiciones].index(encontrada["valor"])
        else:
            etiqueta_actual = f"{actual} (fuera del catálogo)"
            etiquetas.append(etiqueta_actual)
            valores[etiqueta_actual] = actual
            indice = len(etiquetas) - 1
    return etiquetas, valores, indice
