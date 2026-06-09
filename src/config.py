import os
from datetime import datetime

#Guardamos la ruta absoluta del archivo para evitar problemas de rutas relativas
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
#Definimos las rutas absolutas para los directorios de data y img
DATA_DIR = os.path.join(BASE_DIR, "data")
IMG_DIR = os.path.join(BASE_DIR, "img")

nom_alumne = "Daniel Toro"
date_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
FILE_PATH = os.path.join(DATA_DIR, "LaLiga_Matches.csv")