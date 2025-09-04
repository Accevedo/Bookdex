import sqlite3
import pandas as pd
from utils.paths import GOLD_DIR, SILVER_DIR

def insertar__libros():
    """
    Inserta los datos del archivo CSV 'libros_limpios.csv' en la tabla 'books' de la base de datos SQLite ubicada en la capa gold.
    Lee los datos procesados desde la capa silver y los inserta en la tabla 'books', utilizando 'INSERT OR IGNORE' para evitar duplicados.
    Muestra la cantidad de libros nuevos insertados y el total actual de libros en la base de datos.
    """
    # Definir rutas de los archivos CSV y la base de datos
    csv_path = SILVER_DIR / "libros_limpios.csv"
    db_path = GOLD_DIR / "books.db"

    # Leer el archivo CSV en un DataFrame
    df = pd.read_csv(csv_path, sep=";", encoding="utf-8")
    print(f"DataFrame cargado: {df.shape[0]} filas")

    # Seleccionar columnas relevantes y convertir a lista de tuplas
    libros = list(df[[
        "title",
        "first_publish_year",
        "book_key",
        "cover_i"
    ]].itertuples(index=False, name=None))

    # Conectar a la base de datos SQLite y realizar inserción
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()

        # Sentencia SQL para insertar evitando duplicados
        sql = """ 
        INSERT OR IGNORE INTO books
        (title, first_publish_year, book_key, cover_i)
        VALUES(?, ?, ?, ?)
        """

        # Ejecutar inserción múltiple
        cursor.executemany(sql, libros)
        conn.commit()

        # Obtener cantidad de filas insertadas y total actual
        total_insertadas = cursor.rowcount
        total_actual = cursor.execute("SELECT COUNT(*) FROM books").fetchone()[0]

        print(f"✅ Libros nuevos insertados: {total_insertadas}")
        print(f"📚 Total de libros en la base de datos: {total_actual}")

def insertar_idiomas():
    # Definir rutas de los archivos CSV y la base de datos
    csv_path = SILVER_DIR / "libros_limpios.csv"
    db_path = GOLD_DIR / "books.db"

    # Leer el archivo CSV en un DataFrame
    df = pd.read_csv(csv_path, sep=";", encoding="utf-8")
    print(f"📄 DataFrame cargado: {df.shape[0]} filas")

    idiomas_expandido = []

    # Iterar sobre cada fila para expandir los idiomas
    for _, row in df.iterrows():
        book_key = row["book_key"]
        idiomas = str(row["language"]).split(",")  # Convertir a string por si hay NaN

        for lang in idiomas:
            lang = lang.strip()
            if lang:  # Evitar strings vacíos
                idiomas_expandido.append((book_key, lang))

    # Conectar a la base de datos SQLite y realizar inserción
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()

        # Sentencia SQL para insertar evitando duplicados
        sql = """
        INSERT OR IGNORE INTO book_languages (book_key, language)
        VALUES (?, ?)
        """

        # Ejecutar inserción múltiple
        cursor.executemany(sql, idiomas_expandido)
        conn.commit()

        # Obtener cantidad de filas insertadas y total actual
        total_insertadas = cursor.rowcount
        total_actual = cursor.execute("SELECT COUNT(*) FROM book_languages").fetchone()[0]

        print(f"✅ Idiomas nuevos insertados: {total_insertadas}")
        print(f"🌐 Total de idiomas en la base de datos: {total_actual}")

def insertar_autores():
    # Definir rutas de los archivos CSV y la base de datos
    csv_path = SILVER_DIR / "libros_limpios.csv"
    db_path = GOLD_DIR / "books.db"

    # Leer el archivo CSV en un DataFrame
    df = pd.read_csv(csv_path, sep=";", encoding="utf-8")
    print(f"📄 DataFrame cargado: {df.shape[0]} filas")

    autores_expandido = []

    # Iterar sobre cada fila para expandir los autores
    for _, row in df.iterrows():
        book_key = row["book_key"]
        ahutors = str(row["author_name"]).split(",")  # Convertir a string por si hay NaN

        for author in ahutors:
            author = author.strip()
            if author:  # Evitar strings vacíos
                autores_expandido.append((book_key, author))

    # Conectar a la base de datos SQLite y realizar inserción
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()

        # Sentencia SQL para insertar evitando duplicados
        sql = """
        INSERT OR IGNORE INTO book_authors (book_key,  author_name)
        VALUES (?, ?)
        """

        # Ejecutar inserción múltiple
        cursor.executemany(sql, autores_expandido)
        conn.commit()

        # Obtener cantidad de filas insertadas y total actual
        total_insertadas = cursor.rowcount
        total_actual = cursor.execute("SELECT COUNT(*) FROM  book_authors").fetchone()[0]

        print(f"✅ Idiomas nuevos insertados: {total_insertadas}")
        print(f"🌐 Total de idiomas en la base de datos: {total_actual}")
