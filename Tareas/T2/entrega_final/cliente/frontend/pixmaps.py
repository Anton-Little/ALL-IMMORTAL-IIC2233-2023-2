from PyQt6.QtGui import QPixmap, QPainter
from PyQt6.QtCore import Qt

import os

tamano_bloque = 32 # Move to parametros probably

class Pixmaps:

    def __init__(self):
        ruta_sprites = os.path.join('entrega_final', 'assets', 'sprites')

        ruta_bloque_fondo = os.path.join(ruta_sprites, 'bloque_fondo.jpeg')
        self.bloque_fondo_pixmap = QPixmap(ruta_bloque_fondo).scaled(tamano_bloque, tamano_bloque) # TODO: Change this

        ruta_bloque_pared = os.path.join(ruta_sprites, 'bloque_pared.jpeg')
        self.bloque_pared_pixmap = QPixmap(ruta_bloque_pared).scaled(tamano_bloque, tamano_bloque) # TODO: Change this

        ruta_conejo = os.path.join(ruta_sprites, 'conejo.png')
        self.conejo_pixmap = QPixmap(ruta_conejo).scaled(tamano_bloque, tamano_bloque) # TODO: Change this

        ruta_canon_arriba = os.path.join(ruta_sprites, 'canon_arriba.png')
        ruta_canon_abajo = os.path.join(ruta_sprites, 'canon_abajo.png')
        ruta_canon_derecha = os.path.join(ruta_sprites, 'canon_derecha.png')
        ruta_canon_izquierda = os.path.join(ruta_sprites, 'canon_izquierda.png')

        self.canon_arriba_pixmap = self.crear_pixmap(ruta_canon_arriba)
        self.canon_abajo_pixmap = self.crear_pixmap(ruta_canon_abajo)
        self.canon_derecha_pixmap = self.crear_pixmap(ruta_canon_derecha)
        self.canon_izquierda_pixmap = self.crear_pixmap(ruta_canon_izquierda)

        ruta_zanahoria_arriba = os.path.join(ruta_sprites, 'zanahoria_arriba.png')
        ruta_zanahoria_abajo = os.path.join(ruta_sprites, 'zanahoria_abajo.png')
        ruta_zanahoria_derecha = os.path.join(ruta_sprites, 'zanahoria_derecha.png')
        ruta_zanahoria_izquierda = os.path.join(ruta_sprites, 'zanahoria_izquierda.png')

        self.zanahoria_arriba_pixmap = self.crear_pixmap(ruta_zanahoria_arriba)
        self.zanahoria_abajo_pixmap = self.crear_pixmap(ruta_zanahoria_abajo)
        self.zanahoria_derecha_pixmap = self.crear_pixmap(ruta_zanahoria_derecha)
        self.zanahoria_izquierda_pixmap = self.crear_pixmap(ruta_zanahoria_izquierda)

        ruta_lobo_derecha_1 = os.path.join(ruta_sprites, 'lobo_horizontal_derecha_1.png')
        ruta_lobo_derecha_2 = os.path.join(ruta_sprites, 'lobo_horizontal_derecha_2.png')
        ruta_lobo_derecha_3 = os.path.join(ruta_sprites, 'lobo_horizontal_derecha_3.png')
        ruta_lobo_izquierda_1 = os.path.join(ruta_sprites, 'lobo_horizontal_izquierda_1.png')
        ruta_lobo_izquierda_2 = os.path.join(ruta_sprites, 'lobo_horizontal_izquierda_2.png')
        ruta_lobo_izquierda_3 = os.path.join(ruta_sprites, 'lobo_horizontal_izquierda_3.png')

        self.lobo_derecha_1_pixmap = self.crear_pixmap(ruta_lobo_derecha_1)
        self.lobo_derecha_2_pixmap = self.crear_pixmap(ruta_lobo_derecha_2)
        self.lobo_derecha_3_pixmap = self.crear_pixmap(ruta_lobo_derecha_3)
        self.lobo_izquierda_1_pixmap = self.crear_pixmap(ruta_lobo_izquierda_1)
        self.lobo_izquierda_2_pixmap = self.crear_pixmap(ruta_lobo_izquierda_2)
        self.lobo_izquierda_3_pixmap = self.crear_pixmap(ruta_lobo_izquierda_3)

        ruta_lobo_arriba_1 = os.path.join(ruta_sprites, 'lobo_vertical_arriba_1.png')
        ruta_lobo_arriba_2 = os.path.join(ruta_sprites, 'lobo_vertical_arriba_2.png')
        ruta_lobo_arriba_3 = os.path.join(ruta_sprites, 'lobo_vertical_arriba_3.png')
        ruta_lobo_abajo_1 = os.path.join(ruta_sprites, 'lobo_vertical_abajo_1.png')
        ruta_lobo_abajo_2 = os.path.join(ruta_sprites, 'lobo_vertical_abajo_2.png')
        ruta_lobo_abajo_3 = os.path.join(ruta_sprites, 'lobo_vertical_abajo_3.png')

        self.lobo_arriba_1_pixmap = self.crear_pixmap(ruta_lobo_arriba_1)
        self.lobo_arriba_2_pixmap = self.crear_pixmap(ruta_lobo_arriba_2)
        self.lobo_arriba_3_pixmap = self.crear_pixmap(ruta_lobo_arriba_3)
        self.lobo_abajo_1_pixmap = self.crear_pixmap(ruta_lobo_abajo_1)
        self.lobo_abajo_2_pixmap = self.crear_pixmap(ruta_lobo_abajo_2)
        self.lobo_abajo_3_pixmap = self.crear_pixmap(ruta_lobo_abajo_3)


        self.crear_combinados()

    def crear_pixmap(self, ruta):
        return QPixmap(ruta).scaled(tamano_bloque, tamano_bloque)

    # Combina dos pixmap
    def combinar_pixmap(self, pm1, pm2):
        pm_combinado = QPixmap(pm1.size())
        pm_combinado.fill(Qt.GlobalColor.transparent)

        pintor = QPainter(pm_combinado)
        pintor.drawPixmap(0, 0, pm1)
        pintor.drawPixmap(0, 0, pm2)
        pintor.end()

        return pm_combinado

    def combinar_con_fondo(self, pm):
        return self.combinar_pixmap(self.bloque_fondo_pixmap, pm)
    
    def crear_combinados(self):
        # --------------------------------- COMBINADOS ----------------------------------------------

        self.conejo_pixmap = self.combinar_con_fondo(self.conejo_pixmap)

        self.canon_arriba_pixmap = self.combinar_con_fondo(self.canon_arriba_pixmap)
        self.canon_abajo_pixmap = self.combinar_con_fondo(self.canon_abajo_pixmap)
        self.canon_derecha_pixmap = self.combinar_con_fondo(self.canon_derecha_pixmap)
        self.canon_izquierda_pixmap = self.combinar_con_fondo(self.canon_izquierda_pixmap)

        self.zanahoria_arriba_pixmap = self.combinar_con_fondo(self.zanahoria_arriba_pixmap)
        self.zanahoria_abajo_pixmap = self.combinar_con_fondo(self.zanahoria_abajo_pixmap)
        self.zanahoria_derecha_pixmap = self.combinar_con_fondo(self.zanahoria_derecha_pixmap)
        self.zanahoria_izquierda_pixmap = self.combinar_con_fondo(self.zanahoria_izquierda_pixmap)

        self.lobo_derecha_1_pixmap = self.combinar_con_fondo(self.lobo_derecha_1_pixmap)
        self.lobo_derecha_2_pixmap = self.combinar_con_fondo(self.lobo_derecha_2_pixmap)
        self.lobo_derecha_3_pixmap = self.combinar_con_fondo(self.lobo_derecha_3_pixmap)
        self.lobo_izquierda_1_pixmap = self.combinar_con_fondo(self.lobo_izquierda_1_pixmap)
        self.lobo_izquierda_2_pixmap = self.combinar_con_fondo(self.lobo_izquierda_2_pixmap)
        self.lobo_izquierda_3_pixmap = self.combinar_con_fondo(self.lobo_izquierda_3_pixmap)

        self.lobo_arriba_1_pixmap = self.combinar_con_fondo(self.lobo_arriba_1_pixmap)
        self.lobo_arriba_2_pixmap = self.combinar_con_fondo(self.lobo_arriba_2_pixmap)
        self.lobo_arriba_3_pixmap = self.combinar_con_fondo(self.lobo_arriba_3_pixmap)
        self.lobo_abajo_1_pixmap = self.combinar_con_fondo(self.lobo_abajo_1_pixmap)
        self.lobo_abajo_2_pixmap = self.combinar_con_fondo(self.lobo_abajo_2_pixmap)
        self.lobo_abajo_3_pixmap = self.combinar_con_fondo(self.lobo_abajo_3_pixmap)
        

