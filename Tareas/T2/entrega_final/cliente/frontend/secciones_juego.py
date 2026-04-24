# En este archivo se guardan las clases con las secciones del frontend del juego:
# Mapa: Representa el laberinto en pantalla
# EstadoPartida: Representa el estado de la partida en pantalla
# Inventario: Representa el inventario en pantalla


from PyQt6.QtWidgets import (QLabel, QPushButton, QGridLayout, QHBoxLayout,
                             QVBoxLayout, QWidget)

from PyQt6.QtCore import QSize


# Clase a cargo de mostrar el estado de la partida
class EstadoPartida(QWidget):

    def __init__(self, senal_pausar, senal_salir) -> None:
        super().__init__()

        self.tiempo_label = QLabel()
        self.vidas_label = QLabel()
        self.lobos_label = QLabel()
        self.puntaje_label = QLabel()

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
        self.vBox.addWidget(self.lobos_label)
        self.vBox.addWidget(self.puntaje_label)
        self.vBox.addLayout(self.botonHBox)

        self.hBox.addLayout(self.vBox)

        self.setLayout(self.hBox)

        self.boton_pausa.clicked.connect(senal_pausar)
        self.boton_salir.clicked.connect(senal_salir)

    def actualizar(self, tiempo, vidas, lobos, puntaje):
        self.set_tiempos_label(tiempo)
        self.set_vidas_label(vidas)
        self.set_lobos_label(lobos)
        self.set_puntaje_label(puntaje)

    def set_tiempos_label(self, segundos):
        if segundos < 0:
            segundos = 0

        self.tiempo_label.setText(f"Tiempo: {segundos} segundos")

    def set_vidas_label(self, vidas):
        self.vidas_label.setText(f"Vidas Restantes: {vidas}")

    def set_lobos_label(self, lobos):
        self.lobos_label.setText(f"Lobos Eliminados: {lobos}")

    def set_puntaje_label(self, puntaje):
        self.puntaje_label.setText(f"Puntaje del Nivel: {puntaje}")

# Clase a cargo de mostrar el inventario
# Arbitrariamente se eligen 9 items como el máximo que se puede mostrar


class Inventario(QWidget):

    def __init__(self, icon_manzana, icon_congelado, senal_colocar) -> None:
        super().__init__()

        self.senal_colocando = senal_colocar

        self.icon_manzana = icon_manzana
        self.icon_congelado = icon_congelado

        self.icon_size = 60

        self.inventario_label = QLabel("Inventario")

        self.inventario_grid = QGridLayout()

        self.caracteres = [[None]*3]*3

        for i in range(3):
            for j in range(3):
                item = self.crear_vacio(i, j)

                self.inventario_grid.addWidget(item, i, j)

        self.inventario_grid.setSpacing(10)

        self.hBox = QHBoxLayout()
        self.vBox = QVBoxLayout()

        self.vBox.addWidget(self.inventario_label)
        self.vBox.addLayout(self.inventario_grid)

        self.hBox.addLayout(self.vBox)

        self.setLayout(self.hBox)

    def actualizar(self, inventario: list):

        self.caracteres = self.buen_formato(inventario)

        for i in range(3):
            for j in range(3):
                c = self.caracteres[i][j]

                self.remover(i, j)

                if c == None:
                    item = self.crear_vacio(i, j)
                else:
                    item = self.crear_item(c)

                self.inventario_grid.addWidget(item, i, j)

    def buen_formato(self, inventario: list):
        mostrable = []

        for y in range(3):  # Muestra hasta 9 items
            fila = []
            for x in range(3):
                i = y*3 + x

                if i < len(inventario):
                    fila.append(inventario[i])
                else:
                    fila.append(None)

            mostrable.append(fila)

        return mostrable

    def crear_vacio(self, i, j):
        item = QLabel(f"({i}, {j})")
        item.setFixedSize(self.icon_size, self.icon_size)

        return item

    def crear_item(self, caracter):
        item = QPushButton()
        if caracter == "BM":
            item.setIcon(self.icon_manzana)
        elif caracter == "BC":
            item.setIcon(self.icon_congelado)

        item.setIconSize(QSize(self.icon_size, self.icon_size))

        item.setFixedSize(60, 60)
        item.clicked.connect(self.clickeado)

        return item

    def remover(self, i, j):
        item_a_borrar = self.inventario_grid.itemAtPosition(i, j)
        if item_a_borrar == None:
            return

        self.inventario_grid.removeItem(item_a_borrar)
        item_a_borrar.widget().deleteLater()

    # Gracias contentidos
    def clickeado(self):
        boton = self.sender()

        idx = self.inventario_grid.indexOf(boton)

        posicion = self.inventario_grid.getItemPosition(idx)

        i, j, a, b = posicion

        caracter = self.caracteres[i][j]

        self.remover(i, j)
        self.senal_colocando.emit(caracter)

        self.index_ultimo_apretado = i*3 + j  # sue me

# ------------------------------------------------------------------------

# Clase a cargo de mostrar el mapa


class Mapa(QWidget):

    def __init__(self, senal_bomba_colocada, senal_mal_click) -> None:
        super().__init__()

        self.senal_bomba_colocada = senal_bomba_colocada
        self.senal_mal_click = senal_mal_click

        self.crear_vista()
        self.modo_botones = False

    def crear_vista(self):

        self.juegoGrid = QGridLayout()

        for i in range(16):
            for j in range(16):
                icon = QLabel(f"{i} {j}")

                icon.setFixedSize(32, 32)
                icon.setScaledContents(True)

                self.juegoGrid.addWidget(icon, i, j)

        self.juegoVBox = QVBoxLayout()
        self.juegoHBox = QHBoxLayout()

        self.juegoHBox.addLayout(self.juegoGrid)
        self.juegoVBox.addLayout(self.juegoHBox)

        self.juegoGrid.setSpacing(0)

        self.setLayout(self.juegoVBox)

    def borrar_item(self, i, j):
        item_a_borrar = self.juegoGrid.itemAtPosition(i, j)

        self.juegoGrid.removeItem(item_a_borrar)

        if type(item_a_borrar.widget()) is QLabel:
            item_a_borrar.widget().deleteLater()

    def borrar_juegoGrid(self):
        for i in range(16):
            for j in range(16):
                self.borrar_item(i, j)

    def refrescar(self):
        if (self.tablero_de_pixmaps == None):
            return

        self.borrar_juegoGrid()

        for i in range(16):
            for j in range(16):
                icon = QLabel(self)

                pixmap_icon = self.tablero_de_pixmaps[i][j]

                icon.setPixmap(pixmap_icon)
                self.juegoGrid.addWidget(icon, i, j)

    # Ok, esto es épico
    # Método que ES un diety
    def activar_modo_botones(self, tablero: list, icon_boton, tamano: int):
        self.modo_botones = True

        for i in range(16):
            for j in range(16):
                if tablero[i][j] != "-":
                    continue

                self.borrar_item(i, j)

                boton = QPushButton(self)

                boton.setIcon(icon_boton)
                boton.setIconSize(QSize(tamano, tamano))
                boton.clicked.connect(self.boton_fondo_apretado)

                boton.setFixedSize(tamano, tamano)

                self.juegoGrid.addWidget(boton, i, j)

    def mousePressEvent(self, event) -> None:
        if not self.modo_botones:
            return

        self.senal_mal_click.emit()

    def boton_fondo_apretado(self):
        boton = self.sender()
        idx = self.juegoGrid.indexOf(boton)
        posicion = self.juegoGrid.getItemPosition(idx)
        i, j, a, b = posicion

        self.senal_bomba_colocada.emit((i, j))

        self.modo_botones = False
