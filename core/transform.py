from utils.paths import BRONZE_DIR, ensure_dirs
from core.loader import cargar_to_silver
import json

# Ensure required directories exist before processing
ensure_dirs()

def clean_to_silver():
    # Get a list of all JSON files in the BRONZE_DIR directory
    archivos = list(BRONZE_DIR.glob("*.json"))
    lista_libros = []
    for archivo in archivos:
        # Open each JSON file and load its content
        with open(archivo, mode='r', encoding="utf-8", newline="") as f:
            contenido = json.load(f)
            #print(contenido)
        
        # Iterate over each book entry in the 'docs' list
        for datos_libro in contenido.get('docs', []):
            # Extract and clean relevant fields from each book entry
            datos_libro = {
                "title": datos_libro.get("title", "").strip(),
                "author_name": ", ".join(datos_libro.get('author_name', [])),
                "first_publish_year" : datos_libro.get("first_publish_year", None),
                "language" : ", ".join(datos_libro.get('language', [])),
                "book_key": datos_libro.get("key", ""),
                "cover_i": datos_libro.get("cover_i", None)
            }
            
            # Add the cleaned book data to the list
            lista_libros.append(datos_libro)

    # Pass the cleaned list of books to cargar_to_silver for further processing
    return cargar_to_silver(lista_libros)
            