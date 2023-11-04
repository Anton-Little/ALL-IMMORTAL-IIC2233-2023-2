from PyQt6 import QtGui
from PyQt6.QtWidgets import (QLabel, QPushButton, QApplication, QGridLayout,
            QHBoxLayout, QVBoxLayout, QDialog, QDialogButtonBox, QWidget)
from PyQt6.QtGui import QPixmap, QFont, QFontDatabase, QPainter

from PyQt6.QtCore import pyqtSignal, Qt, QTimer

from frontend import pixmaps # xd

# TODO: Global!?
PMS = None

# Clase a cargo de mostrar el estado de la partida
class EstadoPartida(QWidget):
    
    def __init__(self) -> None:
        super().__init__()

        self.tiempo_label = QLabel()
        self.vidas_label = QLabel()

        self.set_tiempos_label(999)
        self.set_vidas_label(3)

        self.boton_salir = QPushButton("Salir")
        self.boton_pausa = QPushButton("Pausa")

        self.botonHBox = QHBoxLayout()
        self.botonHBox.addWidget(self.boton_salir)
        self.botonHBox.addWidget(self.boton_pausa)

        self.hBox = QHBoxLayout()
        self.vBox = QVBoxLayout()

        self.vBox.addWidget(self.tiempo_label)
        self.vBox.addWidget(self.vidas_label)
        self.vBox.addLayout(self.botonHBox)

        self.hBox.addLayout(self.vBox)

        self.setLayout(self.hBox)

    def actualizar(self, tiempo, vidas):
        self.set_tiempos_label(tiempo)
        self.set_vidas_label(vidas)

    def set_tiempos_label(self, segundos):
        if segundos < 0:
            segundos = 0

        self.tiempo_label.setText(f"Tiempo: {segundos} segundos")
    
    def set_vidas_label(self, vidas):
        self.vidas_label.setText(f"Vidas Restantes: {vidas}")

# Clase a cargo de mostrar el inventario
class Inventario(QWidget):
    def __init__(self) -> None:
        super().__init__()

        self.inventario_label = QLabel("Inventario")

        self.bad_grid = QGridLayout()

        for i in range(3):
            for j in range(3):
                item = QLabel(f"({i}, {j})")
                item.setFixedSize(60, 60)

                self.bad_grid.addWidget(item, i, j)

        self.bad_grid.setSpacing(10)

        self.hBox = QHBoxLayout()
        self.vBox = QVBoxLayout()

        self.vBox.addWidget(self.inventario_label)
        self.vBox.addLayout(self.bad_grid)

        self.hBox.addLayout(self.vBox)

        self.setLayout(self.hBox)

# ---------------------------------------------------------------------------------------------------

# Clase a cargo de mostrar el mapa
class Mapa(QWidget):

    def __init__(self) -> None:
        super().__init__()

        self.crear_tablero()

    def crear_tablero(self):
        self.tablero = [['-']*16]*16

        self.juegoGrid = QGridLayout()

        for i in range(16):
            for j in range(16):
                icon = QLabel(self)

                icon.setPixmap(PMS.bloque_fondo_pixmap)  

                icon.setFixedSize(32, 32)
                icon.setScaledContents(True)

                self.juegoGrid.addWidget(icon, i, j)
        
        self.juegoVBox = QVBoxLayout()
        self.juegoHBox = QHBoxLayout()

        self.juegoHBox.addLayout(self.juegoGrid)
        self.juegoVBox.addLayout(self.juegoHBox)

        self.juegoGrid.setSpacing(0)

        self.setLayout(self.juegoVBox)

    def borrar_juegoGrid(self):
        for i in range(16):
            for j in range(16):
                item_a_borrar = self.juegoGrid.itemAtPosition(i, j)

                self.juegoGrid.removeItem(item_a_borrar)
                
                if type(item_a_borrar.widget()) is QLabel:
                    item_a_borrar.widget().deleteLater()

    def refrescar(self):
        if(self.tablero == None):
            return

        self.borrar_juegoGrid()

        for i in range(16):
            for j in range(16):
                icon = QLabel(self)

                pixmap_icon = self.pixmap_of(self.tablero[i][j])

                icon.setPixmap(pixmap_icon)
                self.juegoGrid.addWidget(icon, i, j)
    
    # Consider a dictionary
    def pixmap_of(self, caracter):

        if caracter == "P":
            return PMS.bloque_pared_pixmap
        elif caracter == "C":
            return PMS.conejo_pixmap
        elif caracter in ["-", "S", "E"]:
            return PMS.bloque_fondo_pixmap
        elif caracter == "LH":
            return PMS.lobo_derecha_1_pixmap
        elif caracter == "LV":
            return PMS.lobo_arriba_1_pixmap
        elif caracter == "CU":
            return PMS.canon_arriba_pixmap
        elif caracter == "CD":
            return PMS.canon_abajo_pixmap
        elif caracter == "CR":
            return PMS.canon_derecha_pixmap
        elif caracter == "CL":
            return PMS.canon_izquierda_pixmap
        elif caracter == "ZU":
            return PMS.zanahoria_arriba_pixmap
        elif caracter == "ZD":
            return PMS.zanahoria_abajo_pixmap
        elif caracter == "ZR":
            return PMS.zanahoria_derecha_pixmap
        elif caracter == "ZL":
            return PMS.zanahoria_izquierda_pixmap
        
        return PMS.zanahoria_arriba_pixmap

class VentanaJuego(QWidget):
    senal_tecla_apretada = pyqtSignal(str)

    def __init__(self) -> None:
        global PMS
        super().__init__()

        PMS = pixmaps.Pixmaps()

        W = 900
        H = 500

        self.setWindowTitle("Ventana de Juego")
        self.setGeometry(100, 100, W, H)

        self.setFixedSize(W, H+50)

        self.setStyleSheet("background-color: pink; color: purple;")

        layoutPrincipal = QHBoxLayout()
        
        vBoxIzquierda = QVBoxLayout()
        self.estado_partida = EstadoPartida()
        self.inventario = Inventario()

        vBoxIzquierda.addWidget(self.estado_partida)
        vBoxIzquierda.addWidget(self.inventario)

        layoutPrincipal.addLayout(vBoxIzquierda)
        self.mapa = Mapa()

        layoutPrincipal.addWidget(self.mapa)
        self.setLayout(layoutPrincipal)

    # ---------------- Métodos llamados por señales --------------------------

    def actualizar_estado_partida(self, segundos, vidas):
        self.estado_partida.actualizar(segundos, vidas)


    def actualizar_laberinto(self, nuevo_tablero: list): # TODO: ADD FPS MODE
        self.mapa.tablero = nuevo_tablero
        self.mapa.refrescar()

    def terminar_juego(self):
        popup = QDialog()

        popup.setWindowTitle("Juego Terminado")
        
        popup_vbox = QVBoxLayout()
        popup_vbox.addWidget(QLabel("¡El juego ha terminado!"))

        popup.setLayout(popup_vbox)
        
        popup.exec()
        exit()

    # ------------------------ Eventos ---------------------------------------

    def keyPressEvent(self, evento):
        key = evento.key()
        if key < 256:
            key = chr(key)

        self.senal_tecla_apretada.emit(key)

        evento.accept()

# ---------------------------------------------------------------------------------------------------


if __name__ == "__main__":
    app = QApplication([])

    window = VentanaJuego()
    window.show()
    app.exec()
    