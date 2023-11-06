
from PyQt6.QtWidgets import (QLabel, QPushButton, QApplication, QGridLayout,
            QHBoxLayout, QVBoxLayout, QDialog, QDialogButtonBox, QWidget)

from PyQt6.QtCore import pyqtSignal, QSize

# Clase a cargo de mostrar el estado de la partida
class EstadoPartida(QWidget):
    
    def __init__(self, senal_pausar, senal_salir) -> None:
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

        self.boton_pausa.clicked.connect(senal_pausar)
        self.boton_salir.clicked.connect(senal_salir)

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

        for y in range(3): # Muestra hasta 9 items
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

        i,j,a,b = posicion
        
        caracter = self.caracteres[i][j]
        
        self.remover(i,j)
        self.senal_colocando.emit(caracter)

        self.index_ultimo_apretado = i*3 + j # sue me

# ---------------------------------------------------------------------------------------------------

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
        if(self.tablero_de_pixmaps == None):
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
        i,j,a,b = posicion

        self.senal_bomba_colocada.emit((i,j))

        self.modo_botones = False



class VentanaJuego(QWidget):
    senal_salir = pyqtSignal()
    senal_pausar = pyqtSignal()
    senal_tecla_apretada = pyqtSignal(str)

    senal_backend_he_colocado_una_bomba = pyqtSignal(int, tuple)

    # Señales internas
    senal_bomba_apretada_desde_inventario = pyqtSignal(str)
    senal_posicion_apretada_desde_mapa = pyqtSignal(tuple)
    senal_mal_click = pyqtSignal()

    def __init__(self, PMS) -> None:
        super().__init__()

        self.PMS = PMS
        self.crear_pixmaps_estaticos(PMS)

        self.senal_bomba_apretada_desde_inventario.connect(self.colocando_bomba)
        self.senal_posicion_apretada_desde_mapa.connect(self.bomba_colocada)
        self.senal_mal_click.connect(self.mal_click_popup)

        W = 900
        H = 500

        self.setWindowTitle("Ventana de Juego")
        self.setGeometry(100, 100, W, H)

        self.setFixedSize(W, H+50)

        self.setStyleSheet("background-color: pink; color: purple;")

        layoutPrincipal = QHBoxLayout()
        
        vBoxIzquierda = QVBoxLayout()
        self.estado_partida = EstadoPartida(self.senal_pausar, self.senal_salir)
        self.inventario = Inventario(PMS.manzana_icon, PMS.congelacion_icon, self.senal_bomba_apretada_desde_inventario)

        vBoxIzquierda.addWidget(self.estado_partida)
        vBoxIzquierda.addWidget(self.inventario)

        layoutPrincipal.addLayout(vBoxIzquierda)
        self.mapa = Mapa(self.senal_posicion_apretada_desde_mapa, self.senal_mal_click)

        layoutPrincipal.addWidget(self.mapa)
        self.setLayout(layoutPrincipal)

    def crear_tablero_de_pixmaps(self, tablero, tablero_porcentajes):
        nuevo_tablero = []

        for y in range(16):
            fila = []
            for x in range(16):
                c = tablero[y][x]
                p = tablero_porcentajes[y][x]

                icon = self.pixmap_of(c, p)

                fila.append(icon)

            nuevo_tablero.append(fila)

        return nuevo_tablero
    
    # Convierte un porcentaje de animación a un frame
    def porcentaje_a_frame(self, porcentaje: float, cantidad_de_frames: int) -> int:
        frame = int(porcentaje * cantidad_de_frames)
        frame = min(frame, cantidad_de_frames-1)

        # Ej: 3 frames (0->33% = 0, 34%->66% = 1, 67%->100% = 2)

        return frame
    
    def pixmap_animado_of(self, caracter, porcentaje):
        PMS = self.PMS

        # Todas las animaciones son de 3 frames
        frame = self.porcentaje_a_frame(porcentaje, 3) 

        if caracter == "ACR":
            return PMS.ACR[frame]
        elif caracter == "ACL":
            return PMS.ACL[frame]
        elif caracter == "ACD":
            return PMS.ACD[frame]
        elif caracter == "ACU":
            return PMS.ACU[frame]
        elif caracter == "ALR":
            return PMS.ALR[frame]
        elif caracter == "ALL": # Nice, Anton Little Litvak
            return PMS.ALL[frame]
        elif caracter == "ALU":
            return PMS.ALU[frame]
        elif caracter == "ALD":
            return PMS.ALD[frame]
        
        return PMS.zanahoria_abajo_pixmap

    # Fue suuuuper entretenido crear el diccionario
    def crear_pixmaps_estaticos(self, PMS):
        self.pixmaps_estaticos = {
            "P":    PMS.bloque_pared_pixmap,
            "C":    PMS.conejo_pixmap,
            "-":    PMS.bloque_fondo_pixmap,
            "S":    PMS.bloque_fondo_pixmap,
            "E":    PMS.bloque_fondo_pixmap,
            "LH":   PMS.lobo_derecha_1_pixmap,
            "LV":   PMS.lobo_arriba_1_pixmap,
            "CU":   PMS.canon_arriba_pixmap,
            "CD":   PMS.canon_abajo_pixmap,
            "CR":   PMS.canon_derecha_pixmap,
            "CL":   PMS.canon_izquierda_pixmap,
            "AZU":  PMS.zanahoria_arriba_pixmap,
            "AZD":  PMS.zanahoria_abajo_pixmap,
            "AZR":  PMS.zanahoria_derecha_pixmap,
            "AZL":  PMS.zanahoria_izquierda_pixmap,
            "BM":   PMS.manzana_burbuja_pixmap,
            "BC":   PMS.congelacion_burbuja_pixmap,
            "EXP":  PMS.explosion_pixmap,
            "SNW":  PMS.congelacion_pixmap,
            "SALU": PMS.SALU,
            "SALD": PMS.SALD,
            "SALR": PMS.SALR,
            "SALL": PMS.SALL
            }

    def pixmap_of(self, caracter, porcentaje):

        # El if esta medio bruto, lo admito
        if caracter[0] == "A" and caracter[1] in ["L", "C"]: 
            return self.pixmap_animado_of(caracter, porcentaje)
        
        default = self.PMS.zanahoria_arriba_pixmap
        return self.pixmaps_estaticos.get(caracter, default)
        
    # ---------------- Métodos llamados por señales --------------------------

    def mal_click_popup(self):
        popup = PopupDialog("\nNo se puede colocar una bomba ahí\n")
        popup.exec()

    def bomba_colocada(self, pos_laberinto):
        index_bomba = self.inventario.index_ultimo_apretado
        self.senal_backend_he_colocado_una_bomba.emit(index_bomba, pos_laberinto)

        self.senal_pausar.emit()

    # Método que invoca un diety
    def colocando_bomba(self, tipo_bomba):
        # Frontend se pone los pantalones
        self.senal_pausar.emit()

        self.mapa.activar_modo_botones(self.tablero, self.PMS.fondo_icon, self.PMS.tamano_bloque)

    def actualizar_inventario(self, inventario: list):
        self.inventario.actualizar(inventario)

    def actualizar_estado_partida(self, segundos: int, vidas: int):
        self.estado_partida.actualizar(segundos, vidas)


    def actualizar_laberinto(self, nuevo_tablero: list, tablero_porcentajes: list):
        self.tablero = nuevo_tablero # Siempre bueno tener un respaldo
        self.mapa.tablero_de_pixmaps = self.crear_tablero_de_pixmaps(nuevo_tablero, tablero_porcentajes)
        self.mapa.refrescar()

    def terminar_juego(self):
        popup = PopupDialog("Fin\n¡El juego ha terminado!", "Juego Terminado")
        popup.exec()
        self.senal_salir.emit()

    def felicitar_juego_terminado(self):
        popup = PopupDialog("¡Haz ganado!\n\n¡¡¡Qué Maquina!!!", "Felicitaciones")

        popup.exec()


    # ------------------------ Eventos ---------------------------------------

    def salir_clickeado(self):
        self.senal_salir.emit()

    def pausar_clickeado(self):
        self.senal_pausar.emit()

    def keyPressEvent(self, evento):
        key = evento.key()
        if key < 256:
            key = chr(key)

        self.senal_tecla_apretada.emit(key)

        evento.accept()

class PopupDialog(QDialog):
    def __init__(self, info: str, titulo="¡Atención!", parent=None):
        super().__init__(parent)

        self.setWindowTitle(titulo)

        QBtn = QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel

        self.buttonBox = QDialogButtonBox(QBtn)
        self.buttonBox.accepted.connect(self.accept)
        self.buttonBox.rejected.connect(self.reject)

        self.layout = QVBoxLayout()
        message = QLabel(info)
        self.layout.addWidget(message)
        self.layout.addWidget(self.buttonBox)
        self.setLayout(self.layout)

# ---------------------------------------------------------------------------------------------------


if __name__ == "__main__":

    app = QApplication([])

    window = VentanaJuego(None)
    window.show()
    app.exec()
    