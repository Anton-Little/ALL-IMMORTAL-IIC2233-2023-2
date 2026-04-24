# Gracias a Rodolfo Palma (en los contenidos) por el código

import socket
from threading import Thread, Lock
from codificacion import Cryptografo
import os
import sys
import json

# Las uso todas, pero nooooo usar * es mala practica >:(
from constantes import (SIZE_BUFFER, MAX_CONEXIONES_SERVIDOR,
                        VERBOSE, ruta_puntajes, ruta_bloqueados)


# Encuentro demasiado innecesario este lock
lock_procesando_respuesta = Lock()


def json_dame_host():
    ruta_json = os.path.join("entrega_final", "cliente", "host_cliente.json")

    with open(ruta_json) as file:
        data = json.load(file)

    # Works 50% of the time a 100% of the time
    return data["host"]


def syster_dame_port():
    puerto = int(sys.argv[1])
    return puerto

# Efectivamente copiaremos este comando a cliente, que atento usted


def obtener_host_y_port():
    # Estos nombres son lo único manteniendome despierto
    host = 0
    port = 0
    try:
        host = json_dame_host()
        port = syster_dame_port()
    except IndexError:
        raise Exception("Recuerde ingresar el puerto por la línea de comandos")
    except KeyError:
        raise Exception("Recuerde colocar un host en el json")
    except FileNotFoundError:
        e = "Recuerde correr este archivo desde el directorio correcto"
        raise Exception(e)

    return (host, port)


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
            if VERBOSE:
                print("Servidor esperando mensaje...")
            bloques_juntos = socket_cliente.recv(SIZE_BUFFER)

            bloques = criptografo.separar_bloques(
                bloques_juntos)  # Se envían todos juntos

            mensaje = criptografo.decodificar_y_decriptar_str(bloques)

            if VERBOSE:
                print("Como servidor, recibí el mensaje: ", mensaje)

            action, info = mensaje.split(":")

            # Es que esta cuestión ni siquiera es un thread, por que rayos me piden usar un lock
            # Más encima estas acciones toman nanosegundos...
            lock_procesando_respuesta.acquire()

            respuesta = ""
            if action == "REQ":  # Request / Pedir datos
                respuesta = manejar_REQ(info)
            elif action == "VAL":  # Validate / Validar usuario
                respuesta = manejar_VAL(info)
            elif action == "STR":  # Store / Guardar datos
                manejar_STR(info)
            else:
                print(f"No se sabe que hacer frente a '{mensaje}'")

            lock_procesando_respuesta.release()

            if respuesta != "" and respuesta != None:
                bloques = criptografo.encriptar_y_codificar_str(respuesta)
                juntos = criptografo.juntar_bloques(bloques)

                if VERBOSE:
                    print("Enviando:", juntos)

                socket_cliente.send(juntos)

        except ConnectionError:
            s = "Cliente desconectado, descarto su conexión y busco otra..."
            print(s)
            return


def manejar_REQ(info):
    if info == "HAL":  # Hall of fame
        respuesta = obtener_puntajes()

        if VERBOSE:
            print(f"Puntajes obtenidos de archivo: >{respuesta}<")

        if respuesta == "" or respuesta == None:
            return None

        respuesta = "HAL:" + respuesta

        return respuesta

# Sacado de la entrega intermedia


def usuario_permitido(nombre: str, usuarios_no_permitidos: list[str]) -> bool:
    if usuarios_no_permitidos == None:
        return True

    return nombre not in usuarios_no_permitidos


def bloqueados() -> list[str]:
    with open(ruta_bloqueados) as archivo:
        data = archivo.read()

    if data == "" or data == None:
        return None

    bloqueados = data.split("\n")

    return bloqueados


def manejar_VAL(info: str):
    usuario = info
    usuarios_no_permitidos = bloqueados()
    permitido = usuario_permitido(usuario, usuarios_no_permitidos)

    respuesta = "VAL:"

    if permitido:
        respuesta += "Y"
    else:
        respuesta += "N"

    respuesta += "," + usuario

    return respuesta


def escribir_puntajes(data):
    with open(ruta_puntajes, 'w') as archivo:
        archivo.write(data)


def manejar_STR(info: str):
    usuario, nivel, puntaje_nivel = info.split(",")
    nivel = int(nivel)

    if nivel < 3:
        s = f"LOG: {usuario} PASO DE NIVEL CON {puntaje_nivel} PUNTOS"
        print(s)

    antiguo = obtener_puntajes()

    if antiguo == None:
        escribir_puntajes(info)
        return

    nuevo_puntaje = puntaje_nivel
    lineas = antiguo.split("\n")
    encontrado = False
    for i in range(len(lineas)):
        u, niv, puntaje = lineas[i].split(",")

        if u == usuario:
            nuevo_puntaje = str(float(puntaje) + float(puntaje_nivel))
            lineas[i] = f"{u},{nivel},{nuevo_puntaje}"
            encontrado = True

    if not encontrado:
        lineas.append(info)

    if nivel == 3:
        s = f"LOG: {usuario} TERMINO_EL_JUEGO CON {nuevo_puntaje}"
        s += " PUNTOS ACUMULADOS"
        print(s)

    data_final = "\n".join(lineas)

    escribir_puntajes(data_final)


if __name__ == "__main__":
    host, port = obtener_host_y_port()
    print("Hola, soy el servidor =)")

    # Creamos el socket, hacemos bind y listen
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.bind((host, port))
    sock.listen()

    counter = 0
    # No veo por que más de 5 clientes se quisiesen conectar,
    # no estoy ni seguro que funciona con más de 1 xd
    while counter < MAX_CONEXIONES_SERVIDOR:
        try:
            palabra = ['', 'más '][counter > 0]
            print(f"Esperando que alguien {palabra}se quiera conectar...")
            # Aceptamos a un cliente
            socket_cliente, address = sock.accept()
            print(f"LOG: CLIENTE CONECTADO DESDE: {address}")

            # Creamos un thread encargado de escuchar a ese cliente
            thread = Thread(target=escuchar_cliente,
                            args=(socket_cliente,), daemon=True)
            thread.start()
            counter += 1
        except ConnectionError:
            print("Ocurrió un error.")

    print(f"Se han conectado más de {MAX_CONEXIONES_SERVIDOR} clientes.")
    print("El servidor ha hecho un buen trabajo, adios...")
    sock.close()
