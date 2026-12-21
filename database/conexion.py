# Imports de librerias.
from pathlib import Path
from dotenv import load_dotenv
from psycopg.rows import dict_row
import psycopg
import os

load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")
carpeta_database = Path(__file__).parent

# Declaracion de conexion y cursor.

def conexion_sql():
    con = psycopg.connect(DATABASE_URL)
    con.row_factory = dict_row
    cur = con.cursor()
    return con, cur

# Consultas SQL.

def crear_tablas():
    conexion, cursor = conexion_sql()
    with open(carpeta_database/"consultas.sql", "r", encoding = "utf-8") as consultas_sql:
        consultas_read = consultas_sql.read()
    try:    
        cursor.execute(consultas_read)
    except Exception as e:
        print(e)
        conexion.rollback()
        raise Exception("Ha ocurrido una Excepcion.")
    else:
        conexion.commit()
    finally:
        cursor.close()
        conexion.close()
