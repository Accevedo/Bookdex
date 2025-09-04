from pathlib import Path

# Ruta base del proyecto (nivel raíz)
BASE_DIR = Path(__file__).resolve().parent.parent

# Carpetas de datos por capa
DATA_DIR = BASE_DIR / "data"
BRONZE_DIR = DATA_DIR / "bronze"
SILVER_DIR = DATA_DIR / "silver"
GOLD_DIR = DATA_DIR / "gold"

# Carpeta de logs
LOGS_DIR = BASE_DIR / "logs"

# Carpeta de SQL (por si quieres usarla luego)
SQL_DIR = BASE_DIR / "sql"

# Función opcional para asegurarse de que todas las carpetas existen
def ensure_dirs():
    for folder in [BRONZE_DIR, SILVER_DIR, GOLD_DIR, LOGS_DIR, SQL_DIR]:
        folder.mkdir(parents=True, exist_ok=True)
