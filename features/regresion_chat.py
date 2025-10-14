import numpy as np
from sklearn.linear_model import LinearRegression
import os

BASE_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "db")
os.makedirs(BASE_DIR, exist_ok=True)

NAMES_DB_FILE = os.path.join(BASE_DIR, "names_db.txt")
if os.path.exists(NAMES_DB_FILE):
    with open(NAMES_DB_FILE, "r") as f:
        file_dbs = f.read().splitlines()
else:
    open(NAMES_DB_FILE, "w").close()
    file_dbs = []

def create_db(nombre_db):
    if nombre_db not in file_dbs:
        open(os.path.join(BASE_DIR, nombre_db + ".txt"), 'w').close()
        with open(NAMES_DB_FILE, "a") as f:
            f.write(nombre_db + "\n")
        file_dbs.append(nombre_db)
        print(f"Base de datos '{nombre_db}' creada.")
    else:
        print(f"La base de datos '{nombre_db}' ya existe.")

def verify_or_create_db(nombre_db):
    if nombre_db not in file_dbs:
        create_db(nombre_db)
    else:
        if not os.path.exists(os.path.join(BASE_DIR, nombre_db + ".txt")):
            open(os.path.join(BASE_DIR, nombre_db + ".txt"), 'w').close()

def process_function(cadena):
    cadena = cadena.strip()
    if cadena.startswith("crear "):
        nombre_db = cadena.split(" ")[1]
        create_db(nombre_db)

    elif cadena.startswith("agregar "):
        nombre_db = cadena.split(" ")[1].split("(")[0]
        verify_or_create_db(nombre_db)
        valores = cadena.split("(")[1].split(")")[0]
        precio, tamano = valores.split(",")

        with open(os.path.join(BASE_DIR, nombre_db + ".txt"), "a") as f:
            f.write(precio.strip() + "," + tamano.strip() + "\n")
        print(f"Datos agregados a '{nombre_db}'")

    elif cadena.startswith("calcular "):
        partes = cadena.split(" ")
        nombre_db = partes[1].split("(")[0]

        if "(" in partes[1] and ")" in partes[1]:
            valores = partes[1].split("(")[1].split(")")[0]
            tamanos_a_predecir = [float(v) for v in valores.split(",")]
        else:
            tamanos_a_predecir = []

        if nombre_db not in file_dbs:
            print(f"Base de datos '{nombre_db}' no encontrada.")
            return

        data_file = os.path.join(BASE_DIR, nombre_db + ".txt")
        data = open(data_file, "r").read().splitlines()
        precios, tamanos = [], []
        for line in data:
            if "," in line:
                precio, tamano = line.split(',')
                precios.append(float(precio))
                tamanos.append(float(tamano))

        if len(precios) < 2:
            print("No hay suficientes datos para calcular la regresión.")
            return

        X = np.array(tamanos).reshape(-1, 1)
        y = np.array(precios)
        model = LinearRegression().fit(X, y)

        for t in tamanos_a_predecir:
            p = model.predict(np.array([[t]]))[0]
            print(f"Predicción para {t}: {p:.2f}")
