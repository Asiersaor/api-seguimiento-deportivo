# Imports de librerias.
from pathlib import Path
import sqlite3

carpeta_database = Path(__file__).parent

# Declaracion de conexion y cursor.

def conexion_sql():
    con = sqlite3.connect(carpeta_database/"futbol.db")
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    return con, cur

# Consultas SQL.

def crear_tablas():
    conexion, cursor = conexion_sql()
    with open(carpeta_database/"consultas.sql", "r", encoding = "utf-8") as consultas_sql:
        consultas_read = consultas_sql.read()
    cursor.executescript(consultas_read)
    conexion.commit()
    cursor.close()
    conexion.close()
