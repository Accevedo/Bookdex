import logging
from utils.paths import LOGS_DIR

def setup_logger(name="bookdex"):
    # Asegurar que el directorio logs/ existe
    LOGS_DIR.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # Evitar duplicados si se llama varias veces
    if not logger.handlers and name != "database":
        log_path = LOGS_DIR / "bookdex.log"
        file_handler = logging.FileHandler(log_path, encoding='utf-8')
        formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
        file_handler.setFormatter(formatter)

        logger.addHandler(file_handler)


    if name == 'database':
        log_path = LOGS_DIR / "database.log"
        file_handler = logging.FileHandler(log_path, encoding="utf-8")
        formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger
