import os 
import json


def descargas(libro, archivo):

    os.makedirs(os.path.dirname(archivo), exist_ok=True)

    with open(archivo, mode='w', encoding="utf-8") as f:
        json.dump(libro, f, indent=4)

    