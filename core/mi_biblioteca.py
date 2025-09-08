import sqlite3
from utils.paths import GOLD_DIR


def consulta_libros():
    #ruta base de datos 
    db_path = GOLD_DIR / "books.db"


    script = """
SELECT 
    b.id,
    b.book_key, 
    b.title, 
    b.first_publish_year,
    GROUP_CONCAT(DISTINCT ba.author_name) AS authores,
    GROUP_CONCAT(DISTINCT bl.language) AS language
FROM books AS b 
JOIN book_authors AS ba ON b.book_key = ba.book_key
JOIN book_languages AS bl ON b.book_key = bl.book_key
GROUP BY b.id;
"""



    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(script)
        libros =  cursor.fetchall()
    
    catalogo = []
    for libro in libros:
        catalogo.append(libro)
    #print(f"libros en la bibloteca {catalogo}")

    return catalogo


def choose_book(id):
    libros = consulta_libros()
    libros_escogidos = tuple(libro for libro in libros if libro[0] == id)
    book_key = libros_escogidos[0][0:2]
    
     #ruta base de datos 
    db_path = GOLD_DIR / "books.db"


    script = """INSERT INTO mi_biblioteca (id, book_key)
        VALUES (?, ?)"""
    
    consulta_resumen = """SELECT 
    mb.id,
    b.title, 
    b.first_publish_year,
    GROUP_CONCAT(DISTINCT ba.author_name) AS autores,
    GROUP_CONCAT(DISTINCT bl.language) AS idiomas,
    mb.fecha_agregado
FROM mi_biblioteca AS mb 
JOIN books AS b ON mb.book_key = b.book_key
JOIN book_authors AS ba ON b.book_key = ba.book_key
JOIN book_languages AS bl ON b.book_key = bl.book_key
GROUP BY mb.id;
"""



    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.executemany(script, [(book_key)])
        conn.commit()
        
        resumen_consulta =  cursor.execute(consulta_resumen)
        mis_libros = resumen_consulta.fetchall()
    
    mi_coleccion = []

    for libro in mis_libros:
        mi_coleccion.append(libro)

    
    return mi_coleccion 



def delete_book(id):
    # Ruta a la base de datos
    db_path = GOLD_DIR / "books.db"
    
    script = """
        DELETE FROM mi_biblioteca
        WHERE id = ?
    """


        
    consulta_resumen = """SELECT 
    mb.id,
    b.title, 
    b.first_publish_year,
    GROUP_CONCAT(DISTINCT ba.author_name) AS autores,
    GROUP_CONCAT(DISTINCT bl.language) AS idiomas,
    mb.fecha_agregado
FROM mi_biblioteca AS mb 
JOIN books AS b ON mb.book_key = b.book_key
JOIN book_authors AS ba ON b.book_key = ba.book_key
JOIN book_languages AS bl ON b.book_key = bl.book_key
GROUP BY mb.id;
"""
    
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(script, (id,))
        conn.commit()

        reseumen_consulta =  cursor.execute(consulta_resumen)
        mis_libros = reseumen_consulta.fetchall()
    
    mi_coleccion = []

    for libro in mis_libros:
        mi_coleccion.append(libro)
    
    return mi_coleccion


def update_book(id_nuevo, id_viejo):
    #ruta de la base de dato 
    db_path = GOLD_DIR / "books.db"

    update_script = """
              with temp_mi_bilbioteca as (
                SELECT book_key
                from books
                where id = ?
                )
                update mi_biblioteca
                set 
                book_key = (SELECT book_key from temp_mi_bilbioteca) 
                where id = ?;            
                """
    consulta_resumen = """SELECT 
    mb.id,
    b.title, 
    b.first_publish_year,
    GROUP_CONCAT(DISTINCT ba.author_name) AS autores,
    GROUP_CONCAT(DISTINCT bl.language) AS idiomas,
    mb.fecha_agregado
FROM mi_biblioteca AS mb 
JOIN books AS b ON mb.book_key = b.book_key
JOIN book_authors AS ba ON b.book_key = ba.book_key
JOIN book_languages AS bl ON b.book_key = bl.book_key
GROUP BY mb.id;
"""
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(update_script, (id_nuevo, id_viejo))

        reseumen_consulta =  cursor.execute(consulta_resumen)
        mis_libros = reseumen_consulta.fetchall()
    
    mi_coleccion = []

    for libro in mis_libros:
        mi_coleccion.append(libro)
    
    return mi_coleccion

    

    

    

