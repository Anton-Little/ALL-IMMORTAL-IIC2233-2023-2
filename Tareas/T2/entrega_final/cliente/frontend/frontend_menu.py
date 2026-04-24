from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import (QLabel, QPushButton, QApplication, QLineEdit,
                             QHBoxLayout, QVBoxLayout, QDialog,
                             QDialogButtonBox, QWidget)
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import pyqtSignal
import os


class Window(QWidget):
    senal_confirmar_iniciar_juego = pyqtSignal()

    senal_ingresar_usuario = pyqtSignal(str)
    senal_salir = pyqtSignal()

    def __init__(self) -> None:
        super().__init__()
        self.kabum = False

        W = 800
        H = 600

        self.setWindowTitle("Menu Principal")
        self.setGeometry(300, 100, W, H)

        self.setStyleSheet("background-color: pink; color: purple;")

        ruta_imagen = os.path.join('entrega_final', 'assets',
                                   'sprites', 'logo.png')
        logo_pixmap = QPixmap(ruta_imagen)
        self.logo = QLabel(self)
        self.logo.setPixmap(logo_pixmap)

        lHbox = QHBoxLayout()
        lHbox.addSpacing(1)
        lHbox.addWidget(self.logo)
        lHbox.addSpacing(1)

        self.input = QLineEdit(self)
        self.input.setPlaceholderText("Ingrese su nombre de usuario")
        self.input.setStyleSheet("background-color: white;")
        self.input.resize(self.input.sizeHint())

        iHbox = QHBoxLayout()
        iHbox.addSpacing(100)
        iHbox.addWidget(self.input)
        iHbox.addSpacing(100)

        self.button = QPushButton("Jugar", self)
        self.button.clicked.connect(self.jugar)
        self.button.resize(self.button.sizeHint())

        self.button2 = QPushButton("Salir", self)
        self.button2.resize(self.button2.sizeHint())
        self.button2.clicked.connect(self.salir)

        bHbox = QHBoxLayout()
        bHbox.addStretch(1)
        bHbox.addWidget(self.button)
        bHbox.addStretch(4)
        bHbox.addWidget(self.button2)
        bHbox.addStretch(1)

        # ------------------------------ Mejores puntuaciones ----------

        self.fame_label = QLabel("Mejores Puntuaciones", self)

        hbox = QHBoxLayout()
        hbox.addStretch(1)
        hbox.addWidget(self.fame_label)
        hbox.addStretch(1)

        texto = "Nada para mostrar todavía"

        self.salon_label = QLabel(texto)

        # -------------------------------------------------------------

        vbox = QVBoxLayout()
        vbox.addLayout(lHbox)
        vbox.addStretch(1)
        vbox.addLayout(iHbox)
        vbox.addStretch(1)
        vbox.addLayout(bHbox)

        vbox.addStretch(1)
        vbox.addLayout(hbox)
        vbox.addWidget(self.salon_label)
        vbox.addStretch(1)
        self.setLayout(vbox)

    # ----------------- Eventos ----------------------------

    def jugar(self) -> None:
        self.senal_ingresar_usuario.emit(self.input.text())

    def salir(self) -> None:
        self.senal_salir.emit()

    # --------------- Llamados por señales ------------------

    def popup(self, info: str) -> None:
        popup = PopupDialog(info)

        popup.exec()

    def informar_iniciar_juego(self, nombre):
        popup = PopupDialog(f"¡Preparesé para ingresar!\n{nombre}")

        popup.exec()

        self.senal_confirmar_iniciar_juego.emit()
        self.hide()

    def actualizar_sala_de_fama(self, hall):
        self.salon_label.setText(hall)

    def servidor_kabum(self):
        if self.kabum:
            return

        self.kabum = True

        if self.isVisible():
            popup = PopupDialog("El Servidor hizo kabum\n\n\tAdios...")
            popup.exec()
            self.senal_salir.emit()


class PopupDialog(QDialog):
    def __init__(self, info: str, parent=None):
        super().__init__(parent)

        self.setWindowTitle("¡Atención!")

        ok = QDialogButtonBox.StandardButton.Ok
        cancel = QDialogButtonBox.StandardButton.Cancel
        QBtn = ok | cancel

        self.buttonBox = QDialogButtonBox(QBtn)
        self.buttonBox.accepted.connect(self.accept)
        self.buttonBox.rejected.connect(self.reject)

        self.layout = QVBoxLayout()
        message = QLabel(info)
        self.layout.addWidget(message)
        self.layout.addWidget(self.buttonBox)
        self.setLayout(self.layout)


if __name__ == "__main__":
    app = QApplication([])
    window = Window()
    window.show()
    app.exec()
