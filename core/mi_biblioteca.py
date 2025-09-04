import sqlite3
from utils.paths import GOLD_DIR


def mi_biblioteca():
    #ruta base de datos 
    db_path = GOLD_DIR / "books.db"


    script = """
SELECT 
    b.id, 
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
    
    coleccion = []
    for libro in libros:
        coleccion.append(libro)
    print(f"libros en la bibloteca {coleccion}")