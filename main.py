from core.api_handler import buscar_libro
from utils.db_initializer import crear_base_datos
from core.to_gold import insertar__libros, insertar_idiomas, insertar_autores
from utils.paths import GOLD_DIR
import sqlite3
from core.mi_biblioteca import mi_biblioteca


#buscar_libro("el principito")

crear_base_datos()

buscar_libro("Harry Potter", "")

def ver_libros_guardados():
    db_path = GOLD_DIR / "books.db"

    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM books")
        libros = cursor.fetchall()

        print("\n📚 Libros guardados en la base de datos:")
        for libro in libros:
            print(libro)

if __name__ == "__main__":
    print("🚀 Iniciando carga en capa GOLD...")
    insertar__libros()
    insertar_idiomas()
    insertar_autores()
    #ver_libros_guardados()
    mi_biblioteca()

