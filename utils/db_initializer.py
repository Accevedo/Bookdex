import sqlite3
from utils.paths import GOLD_DIR, SQL_DIR
from utils.logger import setup_logger

def crear_base_datos(forzar_recreacion=True):
    logger = setup_logger("database")

    db_path = GOLD_DIR / "books.db"
    logger.debug(f"Ruta de la base de datos: {db_path}")

    # Eliminar la base de datos si ya existe y se solicita recreación
    if db_path.exists() and forzar_recreacion:
        db_path.unlink()
        logger.info(f"🗑️ Base de datos eliminada: {db_path}")

    print("💾 Creando la base de datos...")

    # Ejecutar todos los scripts SQL
    scripts = [
        SQL_DIR / "books.sql",
        SQL_DIR / "book_authors.sql",
        SQL_DIR / "book_languages.sql",
        SQL_DIR / "mi_biblioteca.sql"
    ]

    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        for script_path in scripts:
            try:
                with open(script_path, encoding="utf-8") as f:
                    script_sql = f.read()
                    cursor.executescript(script_sql)
                    logger.info(f"✅ Tabla creada desde: {script_path.name}")
            except Exception as e:
                logger.error(f"❌ Error al crear tabla desde {script_path.name}: {e}")
