print("Hola, soy el servidor")
# Gracias a Rodolfo Palma (en los contenidos) por el código

import socket
from threading import Thread
from codificacion import Cryptografo
import os
#from constantes import HOST_DEFECTO, PORT_DEFECTO, SIZE_BUFFER

VERBOSE = True # Poner True si quieres que el servidor imprima todos los mensajes que le llegan

HOST_DEFECTO = ""
PORT_DEFECTO = 8005
SIZE_BUFFER = 4096

# Usamos nuestras constantes
host = HOST_DEFECTO
port = PORT_DEFECTO

# Creamos el socket, hacemos bind y listen
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.bind((host, port))
sock.listen()

ruta_puntajes = os.path.join("entrega_final", "servidor", "puntajes.txt")
ruta_bloqueados = os.path.join("entrega_final", "servidor", "bloqueados.txt")

def obtener_puntajes():
    data = []
    with open(ruta_puntajes) as archivo:
        data = archivo.read()

    return data


# Función encargada de escuchar a 1 cliente
def escuchar_cliente(socket_cliente: socket.socket) -> None:
    criptografo = Cryptografo()

    while True:
        try:
            print("Iniciamos...")
            bloques_juntos = socket_cliente.recv(SIZE_BUFFER)

            bloques = criptografo.separar_bloques(bloques_juntos) # Se envían todos juntos

            mensaje = criptografo.decodificar_y_decriptar_str(bloques)

            if VERBOSE:
                print("Como servidor, recibí el mensaje: ", mensaje)

            action, info = mensaje.split(":")

            respuesta = ""
            if action == "REQ": # Request
                if info == "HAL": # Hall of fame
                    respuesta = obtener_puntajes()
                    
                    if respuesta != "" and respuesta != None:
                        respuesta = "HAL:" + respuesta

                if VERBOSE:
                    print(f"Puntajes obtenidos de archivo: >{respuesta}<")

                if respuesta == None:
                    respuesta = ""

            elif action == "STR": # Store
                if VERBOSE:
                    print("Storing info?")
            else:
                if VERBOSE:
                    print(f"No se sabe que hacer frente a '{mensaje}'")

            if respuesta != "":
                bloques_a_enviar = criptografo.encriptar_y_codificar_str(respuesta)

                if VERBOSE:
                    print("Enviando:", bloques_a_enviar)

                for bloque in bloques_a_enviar:
                    socket_cliente.send(bloque)

        except ConnectionError:
            # Ante un error, se acaba la conexión
            print("Hubo un error, lo detecté yo, el servidor")
            return


if __name__ == "__main__":
    counter = 0
    while counter < 5:
        try:
            print("Esperando que alguien se quiera conectar...")
            # Aceptamos a un cliente
            socket_cliente, address = sock.accept()
            print("Conexión aceptada desde", address)

            # Creamos un thread encargado de escuchar a ese cliente
            thread = Thread(target=escuchar_cliente,
                            args=(socket_cliente,), daemon=True)
            thread.start()
            counter += 1
        except ConnectionError:
            print("Ocurrió un error.")

    sock.close()
