from PyQt6 import QtGui
from PyQt6.QtWidgets import (QLabel, QPushButton, QApplication, QGridLayout,
            QHBoxLayout, QVBoxLayout, QDialog, QDialogButtonBox, QWidget)
from PyQt6.QtGui import QPixmap, QFont, QFontDatabase, QPainter

from PyQt6.QtCore import pyqtSignal, Qt
import os
import sys


ruta_sprites = os.path.join('entrega_final', 'assets', 'sprites')
ruta_bloque_fondo = os.path.join(ruta_sprites, 'bloque_fondo.jpeg')

ruta_bloque_pared = os.path.join(ruta_sprites, 'bloque_pared.jpeg')

ruta_conejo = os.path.join(ruta_sprites, 'conejo.png')

def combined_pixmap(pm1, pm2):

        combined_image = QPixmap(pm1.size())
        combined_image.fill(Qt.GlobalColor.transparent)

        painter = QPainter(combined_image)
        painter.drawPixmap(0, 0, pm1)
        painter.drawPixmap(0, 0, pm2)
        painter.end()

        return combined_image

class VentanaJuego(QWidget):

    def __init__(self) -> None:
        super().__init__()

        W = 1200
        H = 600

        self.setWindowTitle("Ventana de Juego")
        self.setGeometry(100, 100, W, H)

        self.setStyleSheet("background-color: pink; color: purple;")

        layoutPrincipal = QHBoxLayout()
        
        self.mapa = Mapa()

        layoutPrincipal.addWidget(self.mapa)
        self.setLayout(layoutPrincipal)

        self.teclas_historial = []
        # -----------------------------------------------------------------------------------

    def actualizar_laberinto(self, nuevo_laberinto):
        self.mapa.actualizar_laberinto(nuevo_laberinto)

    def keyPressEvent(self, evento):

        key = evento.key()
        if key < 256:
            key = chr(key)

        self.teclas_historial.append(key)

        if key == 'D':
            print("D pressed", key)

        if key == 'W':
            print("Adding conejo")

            conejo = print(self.mapa.bloque_fondo_pixmap, self.mapa.conejo_pixmap)

            matar = self.mapa.juegoGrid.itemAtPosition(3, 2)
            self.mapa.juegoGrid.removeItem(matar)
            matar.widget().deleteLater()
            self.mapa.juegoGrid.addWidget(conejo, 3, 2)

        evento.accept()
        
# Clase a cargo de mostrar el mapa
class Mapa(QWidget):

    def __init__(self) -> None:
        super().__init__()

        self.tamano_bloque = 32 # Move to parametros probably

        self.bloque_fondo_pixmap = QPixmap(ruta_bloque_fondo).scaled(self.tamano_bloque, self.tamano_bloque) # TODO: Change this
        self.bloque_pared_pixmap = QPixmap(ruta_bloque_pared).scaled(self.tamano_bloque, self.tamano_bloque) # TODO: Change this

        self.conejo_pixmap = QPixmap(ruta_conejo).scaled(self.tamano_bloque, self.tamano_bloque)

        self.crear_laberinto()

    def crear_laberinto(self):
        self.juegoGrid = QGridLayout()

        for i in range(16):
            for j in range(16):
                icon = QLabel(self)

                icon.setPixmap(self.bloque_fondo_pixmap)  

                if i % 4 == 1 and j % 2 == 0:
                    icon.setPixmap(combined_pixmap(self.bloque_fondo_pixmap, self.conejo_pixmap))

                icon.setFixedSize(self.tamano_bloque, self.tamano_bloque)

                self.juegoGrid.addWidget(icon, i, j)

        self.juegoGrid.setSpacing(1)
        
        self.juegoVBox = QVBoxLayout()
        self.juegoHBox = QHBoxLayout()

        self.juegoHBox.addLayout(self.juegoGrid)
        self.juegoVBox.addLayout(self.juegoHBox)

        self.setLayout(self.juegoVBox)

    def borrar_juegoGrid(self):
        for i in range(16):
            for j in range(16):
                item_a_borrar = self.juegoGrid.itemAtPosition(i, j)
                self.juegoGrid.removeItem(item_a_borrar)
                
                item_a_borrar.widget().deleteLater()


    def actualizar_laberinto(self, nuevo_laberinto):

        self.borrar_juegoGrid()

        for i in range(16):
            for j in range(16):
                icon = QLabel(self)

                if nuevo_laberinto[i][j] == "P":
                    icon.setPixmap(self.bloque_pared_pixmap)  
                else:
                    icon.setPixmap(self.bloque_fondo_pixmap)

                if i % 4 == 1 and j % 2 == 1:
                    icon = ImageOverlayApp(self.bloque_fondo_pixmap, self.conejo_pixmap)

                icon.setFixedSize(self.tamano_bloque, self.tamano_bloque)

                self.juegoGrid.addWidget(icon, i, j)
    
if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = VentanaJuego()
    window.show()
    sys.exit(app.exec())
