# Main para la ventana de juego, TODO: Juntar con c_main.py

from backend import backend_juego
from frontend import frontend_juego
from PyQt6.QtWidgets import QApplication
#from constantes import PORT_DEFECTO, HOST_DEFECTO

from PyQt6.QtGui import QFont
import sys

if __name__ == "__main__":
    # Hook para imprimir errores
    def hook(type_, value, traceback):
        print(type_)
        print(traceback)
    sys.__excepthook__ = hook

    app = QApplication(sys.argv)
    app.setFont(QFont("Garamond", 15))

    # Usamos nuestras constantes
    #host = HOST_DEFECTO
    #port = PORT_DEFECTO

    # Instanciamos nuestro backend y frontend
    backend = backend_juego.BackendJuego()
    frontend = frontend_juego.VentanaJuego()

    # Conectamos señales

    # Mover al conejo
    frontend.senal_tecla_apretada.connect(backend.procesar_tecla)

    backend.senal_actualizar_laberinto.connect(frontend.actualizar_laberinto)
    backend.senal_actualizar_estado_partida.connect(frontend.actualizar_estado_partida)
    backend.senal_mostrar_termino_juego.connect(frontend.terminar_juego)

    backend.procesar_nuevo_nivel("tablero_testeo.txt")

    # Mostramos la ventana y ejecutamos pyqt
    frontend.show()
    sys.exit(app.exec())
