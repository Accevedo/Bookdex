from utils.paths import SILVER_DIR, ensure_dirs
import pandas as pd


def cargar_to_silver(lista_libros= []):
    ensure_dirs()
    df = pd.DataFrame(lista_libros)
    output_path = SILVER_DIR / "libros_limpios.csv"
    print(df.shape)
    df.to_csv(output_path, sep=";", index=False, encoding="utf-8")