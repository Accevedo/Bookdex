import requests
import json
from utils.guradar_descarga import descargas
from datetime import datetime
from utils.paths import BRONZE_DIR, ensure_dirs, SILVER_DIR
from utils.logger import setup_logger
from core.transform import clean_to_silver


ensure_dirs()
logger = setup_logger()

def consult_titulo(title="Harry Potter"):
    try:
        url = "https://openlibrary.org/search.json"
        params = {"title": title,
                  "limit": 2
                  }
        logger.debug(f"Llamando a la api con URL: {url}  y parametros: {params} ")
        resultado = requests.get(url, params=params, timeout=5)
        resultado.raise_for_status()
        formato_json = resultado.json()
        nombre_archivo = BRONZE_DIR / f"{title.strip()}_{datetime.now().isoformat(timespec='seconds').replace(':', '-')}.json"

        if formato_json['numFound'] == 0:
            logger.warning(f"No se encontraron resultados para el título: {title}")
            return

        descargas(formato_json, nombre_archivo)
       
        if BRONZE_DIR:
            logger.info(f"Se ha guardado la carga en: {BRONZE_DIR}")
       
        clean_to_silver()
        
        if SILVER_DIR:
            logger.info(f"Datos transformados y guardados en: {SILVER_DIR}")

    except requests.Timeout:
        logger.error("El tiempo de respuesta del API se ha extendido")
    except requests.exceptions.HTTPError as e:
        logger.error(f"Error en la API http: {e}")
    except requests.exceptions.RequestException:
        logger.error("No se pudo conectar a la pelicula")


def consulta_autor(autor="J.K. Rowling"):
    try:
        url = "https://openlibrary.org/search.json"
        params = {"author": autor,
                  "limit": 2
                  }
        logger.debug(f"Llamando a la api con URL: {url}  y parametros: {params} ")
        resultado = requests.get(url, params=params, timeout=5)
        resultado.raise_for_status()
        formato_json = resultado.json()
        nombre_archivo = BRONZE_DIR / f"{autor}_{datetime.now().isoformat(timespec='seconds').replace(':', '-')}.json"

        if formato_json['numFound'] == 0:
            logger.warning(f"No se encontraron resultados para el autor: {autor}")
            return

        descargas(formato_json, nombre_archivo)
       
        if BRONZE_DIR:
            logger.info(f"Se ha guardado la carga en: {BRONZE_DIR}")
       
        clean_to_silver()
        
        if SILVER_DIR:
            logger.info(f"Datos transformados y guardados en: {SILVER_DIR}")

    except requests.Timeout:
        logger.error("El tiempo de respuesta del API se ha extendido")
    except requests.exceptions.HTTPError as e:
        logger.error(f"Error en la API http: {e}")
    except requests.exceptions.RequestException:
        logger.error("No se pudo conectar a la pelicula")


def consulta_autor_y_titulo(autor="Miguel de Cervantes Saavedra", title="Don Quijote de la Mancha"):
    try:
        url = "https://openlibrary.org/search.json"
        params = {"author": autor,
                  "title": title,
                  "limit": 2
                  }
        logger.debug(f"Llamando a la api con URL: {url}  y parametros: {params} ")
        resultado = requests.get(url, params=params, timeout=5)
        resultado.raise_for_status()
        formato_json = resultado.json()
        nombre_archivo = BRONZE_DIR / f"{autor.strip()}_{title.strip()}_{datetime.now().isoformat(timespec='seconds').replace(':', '-')}.json"

        if formato_json['numFound'] == 0:
            logger.warning(f"No se encontraron resultados para el autor: {autor} y título: {title}")
            return

        descargas(formato_json, nombre_archivo)
       
        if BRONZE_DIR:
            logger.info(f"Se ha guardado la carga en: {BRONZE_DIR}")
       
        clean_to_silver()
        
        if SILVER_DIR:
            logger.info(f"Datos transformados y guardados en: {SILVER_DIR}")

    except requests.Timeout:
        logger.error("El tiempo de respuesta del API se ha extendido")
    except requests.exceptions.HTTPError as e:
        logger.error(f"Error en la API http: {e}")
    except requests.exceptions.RequestException:
        logger.error("No se pudo conectar a la pelicula")



def buscar_libro(titulo=None, autor=None):
    if not titulo and not autor:
        logger.warning(f"Busqueda iniciada por titulo: El usuario no ingresó título ni autor")
        return "Debe ingresar al menos un título"
    elif titulo and not autor:
        logger.info(f"Busqueda iniciada por titulo: {titulo}")
        return consult_titulo(titulo)
    elif autor and not titulo:
        logger.info(f"Busqueda iniciada por autor: {autor}")
        return consulta_autor(autor)
    else:
        logger.info(f"Busqueda iniciada por titulo: {titulo} y autor: {autor}")
        return consulta_autor_y_titulo(autor, titulo)
    