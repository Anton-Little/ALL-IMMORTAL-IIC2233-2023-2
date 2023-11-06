# Main para la ventana de juego, TODO: Juntar con c_main.py

from backend import backend_menu
from backend import backend_juego

from frontend import frontend_menu
from frontend import frontend_juego

from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QFont
import sys

from frontend import pixmaps

#from constantes import PORT_DEFECTO, HOST_DEFECTO

HOST_DEFECTO = "localhost"
PORT_DEFECTO = 8005

back_juego = None
front_juego = None

def iniciar_juego():
    back_juego.ir_a_nivel(1)
    front_juego.show()
    
if __name__ == "__main__":
    # Hook para imprimir errores
    def hook(type_, value, traceback):
        print(type_)
        print(traceback)
    sys.__excepthook__ = hook

    app = QApplication(sys.argv)
    app.setFont(QFont("Garamond", 15))

    # Usamos nuestras constantes
    host = HOST_DEFECTO
    port = PORT_DEFECTO

    # ----------------- MENU ----------------------------

    # Instanciamos nuestro backend y frontend
    back_menu = backend_menu.BackendMenu(host, port)
    front_menu = frontend_menu.Window()

    # Conectamos señales
    front_menu.senal_salir.connect(back_menu.terminar_ejecucion)
    front_menu.senal_ingresar_usuario.connect(back_menu.revisar_usuario)
    
    back_menu.senal_actualizar_puntajes.connect(front_menu.actualizar_sala_de_fama)
    back_menu.senal_popup.connect(front_menu.popup)

    # ----------------- JUEGO ---------------------------
    PMS = pixmaps.Pixmaps()

    # Instanciamos nuestro backend y frontend
    back_juego = backend_juego.BackendJuego()
    front_juego = frontend_juego.VentanaJuego(PMS)

    # Conectamos señales
    front_juego.senal_tecla_apretada.connect(back_juego.procesar_tecla)
    front_juego.senal_salir.connect(back_juego.salir)
    front_juego.senal_pausar.connect(back_juego.pausar)
    front_juego.senal_backend_he_colocado_una_bomba.connect(back_juego.colocar_bomba)

    back_juego.senal_actualizar_laberinto.connect(front_juego.actualizar_laberinto)
    back_juego.senal_actualizar_estado_partida.connect(front_juego.actualizar_estado_partida)
    back_juego.senal_actualizar_inventario.connect(front_juego.actualizar_inventario)

    back_juego.senal_mostrar_termino_juego.connect(front_juego.terminar_juego)
    back_juego.senal_juego_terminado_bien.connect(front_juego.felicitar_juego_terminado)
    

    # -------------------------------------------------------

    # Señales comunicación entre ventanas:
    back_menu.senal_informar_iniciar_juego.connect(front_menu.informar_iniciar_juego)
    front_menu.senal_confirmar_iniciar_juego.connect(back_menu.iniciar_juego)

    back_menu.senal_iniciar_juego.connect(iniciar_juego)

    front_menu.show()

    sys.exit(app.exec())
