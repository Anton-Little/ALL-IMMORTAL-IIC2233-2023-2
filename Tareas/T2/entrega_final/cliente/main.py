# Main del cliente,
# Instancia el backend & frontend de menu & juego
# Adicionalmente instancia el network (BackendNetworking)
# y se lo envía a los otros dos backend como instancia

from backend import backend_menu
from backend import backend_juego

from backend import backend_networking

from frontend import frontend_menu
from frontend import frontend_juego

from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QFont
import sys
import os
import json


def iniciar_juego(nombre_usuario, nivel, puntaje):
    back_juego.iniciar(nombre_usuario, nivel)
    front_juego.show()


def json_dame_host():
    ruta_json = os.path.join("entrega_final", "cliente", "host_cliente.json")

    with open(ruta_json) as file:
        data = json.load(file)

    # Works 50% of the time a 100% of the time
    return data["host"]


def syster_dame_port():
    puerto = int(sys.argv[1])
    return puerto

# Efectivamente copiaremos este comando a servidor, que atento usted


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


if __name__ == "__main__":
    # Hook para imprimir errores
    def hook(type_, value, traceback):
        print(type_)
        print(traceback)
    sys.__excepthook__ = hook

    app = QApplication(sys.argv)
    app.setFont(QFont("Garamond", 15))

    host, port = obtener_host_y_port()

    network = backend_networking.BackendNetworking(host, port)

    # ----------------- MENU ----------------------------

    # Instanciamos nuestro backend y frontend
    back_menu = backend_menu.BackendMenu()
    front_menu = frontend_menu.Window()

    # Conectamos señales
    front_menu.senal_salir.connect(back_menu.terminar_ejecucion)
    front_menu.senal_ingresar_usuario.connect(back_menu.revisar_usuario)
    front_menu.senal_confirmar_iniciar_juego.connect(back_menu.iniciar_juego)

    back_menu.senal_actualizar_puntajes.connect(
        front_menu.actualizar_sala_de_fama)
    back_menu.senal_informar_iniciar_juego.connect(
        front_menu.informar_iniciar_juego)

    back_menu.senal_popup.connect(front_menu.popup)

    # ----------------- JUEGO ---------------------------
    # Instanciamos nuestro backend y frontend
    back_juego = backend_juego.BackendJuego()
    front_juego = frontend_juego.VentanaJuego()

    # Conectamos señales
    front_juego.senal_tecla_apretada.connect(back_juego.procesar_tecla)
    front_juego.senal_salir.connect(back_juego.salir)
    front_juego.senal_pausar.connect(back_juego.pausar)
    front_juego.senal_backend_he_colocado_una_bomba.connect(
        back_juego.colocar_bomba)

    back_juego.senal_actualizar_laberinto.connect(
        front_juego.actualizar_laberinto)
    back_juego.senal_actualizar_estado_partida.connect(
        front_juego.actualizar_estado_partida)
    back_juego.senal_actualizar_inventario.connect(
        front_juego.actualizar_inventario)

    back_juego.senal_mostrar_termino_juego.connect(front_juego.terminar_juego)
    back_juego.senal_juego_terminado_bien.connect(
        front_juego.felicitar_juego_terminado)

    # ----------------------- COMUNICACIÓN ENTRE VENTANAS ---------------------

    # La función iniciar_juego se encuentra al principio de este archivo
    back_menu.senal_iniciar_juego.connect(iniciar_juego)

    # ----------------------------- NETWORKING --------------------------------

    back_menu.conectar_networking(network)
    back_juego.conectar_networking(network)

    network.senal_servidor_kabum.connect(front_menu.servidor_kabum)
    network.senal_servidor_kabum.connect(front_juego.servidor_kabum)

    # ----------------------------- START -------------------------------------

    front_menu.show()

    sys.exit(app.exec())
