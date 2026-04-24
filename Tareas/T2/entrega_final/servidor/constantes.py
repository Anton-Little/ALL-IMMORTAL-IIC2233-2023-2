# El equivalente de parametros.py pero para servidor
import os

SIZE_BUFFER = 4096
MAX_CONEXIONES_SERVIDOR = 5
# Poner True si quieres que el servidor imprima todos los mensajes que le llegan
VERBOSE = False

ruta_puntajes = os.path.join("entrega_final", "servidor", "puntajes.txt")
ruta_bloqueados = os.path.join("entrega_final", "servidor", "bloqueados.txt")
