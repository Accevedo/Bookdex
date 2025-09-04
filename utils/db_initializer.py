import sqlite3
from utils.paths import GOLD_DIR, SQL_DIR


def crear_base_datos(forzar_recreacion=True):

    #ruta base de datos 
    db_path = GOLD_DIR / "books.db"

    #srcipt sql
   # Scripts SQL
    tablas = [
        SQL_DIR / "books.sql",
        SQL_DIR / "book_authors.sql",
        SQL_DIR / "book_languages.sql",
        SQL_DIR / "mi_biblioteca.sql"
    ]

    #Forezar recreacion: Eliminar el archivo solo una vez 
    if db_path.exists() and forzar_recreacion:
        print("Eliminado base de datos exisitentes...")
        db_path.unlink()
    
    print("💾 Creando la base de datos")

    #conectar y ejecutar los script 
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
    
        for tabla in tablas:
            with open(tabla, encoding="utf-8") as f:
                script_sql = f.read()
                cursor.executescript(script_sql)