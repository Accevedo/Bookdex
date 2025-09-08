from core.api_handler import buscar_libro
from utils.db_initializer import crear_base_datos
from core.to_gold import insertar__libros, insertar_idiomas, insertar_autores
from utils.paths import GOLD_DIR
import sqlite3
from core.mi_biblioteca import consulta_libros, choose_book, delete_book, update_book


#buscar_libro("el principito")

crear_base_datos()

buscar_libro("El principito", "")

insertar__libros()
insertar_idiomas()
insertar_autores()


def mostrar_menu():
    print("\n📚 MENÚ DE OPCIONES GOLD")
    print("5. consultar libro (Mi Biblioteca)")
    print("6. Seleccionar un libro")
    print("7. Eliminar Libro")
    print("8. actualizar Libro")
    print("9. Salir")

def elegir_opciones():
    mostrar_menu()
    while True:
        opcion = input("Elige una opción (5-9: ")

        if opcion == "5":
            print(consulta_libros())
        elif opcion == "6":
            libro_id = int(input("Seleccione el ID del Libro que desea guardar "))
            print(choose_book(libro_id))
        elif opcion == "7":
            libro_id = int(input("Seleccione el ID del Libro que desea eliminar"))
            print(delete_book(libro_id))
        elif opcion == "8":
            try:
                id_nuevo = int(input("Coloque el nuevo ID "))
                id_viejo = int(input("Coloque el ID que desea cambiar"))
                print(update_book(id_nuevo, id_viejo))
            except ValueError:
                print("Ambos numeros deben ser enteros")
        elif opcion == "9":
            print("Saliendo del programa")
            break





if __name__ == "__main__":
    print("🚀 Iniciando carga en capa GOLD...")
    elegir_opciones()





# def ver_libros_guardados():
#     db_path = GOLD_DIR / "books.db"

#     with sqlite3.connect(db_path) as conn:
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM books")
#         libros = cursor.fetchall()

#         print("\n📚 Libros guardados en la base de datos:")
#         for libro in libros:
#             print(libro)

# if __name__ == "__main__":
#     print("🚀 Iniciando carga en capa GOLD...")
#     insertar__libros()
#     insertar_idiomas()
#     insertar_autores()
#     #ver_libros_guardados()
#     consulta_libros()
#     choose_book()

