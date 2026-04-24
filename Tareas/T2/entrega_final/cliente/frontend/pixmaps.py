# Clase que contiene todos los pixmap usados por el frontend
# Los crea desde archivos, y si es necesario los combina entre sí

from PyQt6.QtGui import QPixmap, QPainter, QIcon
from PyQt6.QtCore import Qt

import os

tamano_bloque = 32  # Move to parametros probably


class Pixmaps:

    def __init__(self):
        self.ruta_sprites = os.path.join('entrega_final', 'assets', 'sprites')

        self.tamano_bloque = tamano_bloque

        self.cargar_pixmaps()
        self.crear_combinados()

    def cargar_pixmaps(self):
        ruta_bloque_fondo = self.crear_ruta_sprite('bloque_fondo.jpeg')
        self.bloque_fondo_pixmap = self.crear_pixmap(ruta_bloque_fondo)

        ruta_bloque_pared = self.crear_ruta_sprite('bloque_pared.jpeg')
        self.bloque_pared_pixmap = self.crear_pixmap(ruta_bloque_pared)

        ruta_conejo = self.crear_ruta_sprite('conejo.png')
        self.conejo_pixmap = self.crear_pixmap(ruta_conejo)

        ruta_conejo_derecha_1 = self.crear_ruta_sprite('conejo_derecha_1.png')
        ruta_conejo_derecha_2 = self.crear_ruta_sprite('conejo_derecha_2.png')
        ruta_conejo_derecha_3 = self.crear_ruta_sprite('conejo_derecha_3.png')
        ruta_conejo_izquierda_1 = self.crear_ruta_sprite(
            'conejo_izquierda_1.png')
        ruta_conejo_izquierda_2 = self.crear_ruta_sprite(
            'conejo_izquierda_2.png')
        ruta_conejo_izquierda_3 = self.crear_ruta_sprite(
            'conejo_izquierda_3.png')
        ruta_conejo_arriba_1 = self.crear_ruta_sprite('conejo_arriba_1.png')
        ruta_conejo_arriba_2 = self.crear_ruta_sprite('conejo_arriba_2.png')
        ruta_conejo_arriba_3 = self.crear_ruta_sprite('conejo_arriba_3.png')
        ruta_conejo_abajo_1 = self.crear_ruta_sprite('conejo_abajo_1.png')
        ruta_conejo_abajo_2 = self.crear_ruta_sprite('conejo_abajo_2.png')
        ruta_conejo_abajo_3 = self.crear_ruta_sprite('conejo_abajo_3.png')

        self.conejo_derecha_1_pixmap = self.crear_pixmap(ruta_conejo_derecha_1)
        self.conejo_derecha_2_pixmap = self.crear_pixmap(ruta_conejo_derecha_2)
        self.conejo_derecha_3_pixmap = self.crear_pixmap(ruta_conejo_derecha_3)
        self.conejo_izquierda_1_pixmap = self.crear_pixmap(
            ruta_conejo_izquierda_1)
        self.conejo_izquierda_2_pixmap = self.crear_pixmap(
            ruta_conejo_izquierda_2)
        self.conejo_izquierda_3_pixmap = self.crear_pixmap(
            ruta_conejo_izquierda_3)
        self.conejo_arriba_1_pixmap = self.crear_pixmap(ruta_conejo_arriba_1)
        self.conejo_arriba_2_pixmap = self.crear_pixmap(ruta_conejo_arriba_2)
        self.conejo_arriba_3_pixmap = self.crear_pixmap(ruta_conejo_arriba_3)
        self.conejo_abajo_1_pixmap = self.crear_pixmap(ruta_conejo_abajo_1)
        self.conejo_abajo_2_pixmap = self.crear_pixmap(ruta_conejo_abajo_2)
        self.conejo_abajo_3_pixmap = self.crear_pixmap(ruta_conejo_abajo_3)

        ruta_canon_arriba = self.crear_ruta_sprite('canon_arriba.png')
        ruta_canon_abajo = self.crear_ruta_sprite('canon_abajo.png')
        ruta_canon_derecha = self.crear_ruta_sprite('canon_derecha.png')
        ruta_canon_izquierda = self.crear_ruta_sprite('canon_izquierda.png')

        self.canon_arriba_pixmap = self.crear_pixmap(ruta_canon_arriba)
        self.canon_abajo_pixmap = self.crear_pixmap(ruta_canon_abajo)
        self.canon_derecha_pixmap = self.crear_pixmap(ruta_canon_derecha)
        self.canon_izquierda_pixmap = self.crear_pixmap(ruta_canon_izquierda)

        ruta_zanahoria_arriba = self.crear_ruta_sprite('zanahoria_arriba.png')
        ruta_zanahoria_abajo = self.crear_ruta_sprite('zanahoria_abajo.png')
        ruta_zanahoria_derecha = self.crear_ruta_sprite(
            'zanahoria_derecha.png')
        ruta_zanahoria_izquierda = self.crear_ruta_sprite(
            'zanahoria_izquierda.png')

        self.zanahoria_arriba_pixmap = self.crear_pixmap(ruta_zanahoria_arriba)
        self.zanahoria_abajo_pixmap = self.crear_pixmap(ruta_zanahoria_abajo)
        self.zanahoria_derecha_pixmap = self.crear_pixmap(
            ruta_zanahoria_derecha)
        self.zanahoria_izquierda_pixmap = self.crear_pixmap(
            ruta_zanahoria_izquierda)

        ruta_lobo_derecha_1 = self.crear_ruta_sprite(
            'lobo_horizontal_derecha_1.png')
        ruta_lobo_derecha_2 = self.crear_ruta_sprite(
            'lobo_horizontal_derecha_2.png')
        ruta_lobo_derecha_3 = self.crear_ruta_sprite(
            'lobo_horizontal_derecha_3.png')
        ruta_lobo_izquierda_1 = self.crear_ruta_sprite(
            'lobo_horizontal_izquierda_1.png')
        ruta_lobo_izquierda_2 = self.crear_ruta_sprite(
            'lobo_horizontal_izquierda_2.png')
        ruta_lobo_izquierda_3 = self.crear_ruta_sprite(
            'lobo_horizontal_izquierda_3.png')

        self.lobo_derecha_1_pixmap = self.crear_pixmap(ruta_lobo_derecha_1)
        self.lobo_derecha_2_pixmap = self.crear_pixmap(ruta_lobo_derecha_2)
        self.lobo_derecha_3_pixmap = self.crear_pixmap(ruta_lobo_derecha_3)
        self.lobo_izquierda_1_pixmap = self.crear_pixmap(ruta_lobo_izquierda_1)
        self.lobo_izquierda_2_pixmap = self.crear_pixmap(ruta_lobo_izquierda_2)
        self.lobo_izquierda_3_pixmap = self.crear_pixmap(ruta_lobo_izquierda_3)

        ruta_lobo_arriba_1 = self.crear_ruta_sprite(
            'lobo_vertical_arriba_1.png')
        ruta_lobo_arriba_2 = self.crear_ruta_sprite(
            'lobo_vertical_arriba_2.png')
        ruta_lobo_arriba_3 = self.crear_ruta_sprite(
            'lobo_vertical_arriba_3.png')
        ruta_lobo_abajo_1 = self.crear_ruta_sprite('lobo_vertical_abajo_1.png')
        ruta_lobo_abajo_2 = self.crear_ruta_sprite('lobo_vertical_abajo_2.png')
        ruta_lobo_abajo_3 = self.crear_ruta_sprite('lobo_vertical_abajo_3.png')

        self.lobo_arriba_1_pixmap = self.crear_pixmap(ruta_lobo_arriba_1)
        self.lobo_arriba_2_pixmap = self.crear_pixmap(ruta_lobo_arriba_2)
        self.lobo_arriba_3_pixmap = self.crear_pixmap(ruta_lobo_arriba_3)
        self.lobo_abajo_1_pixmap = self.crear_pixmap(ruta_lobo_abajo_1)
        self.lobo_abajo_2_pixmap = self.crear_pixmap(ruta_lobo_abajo_2)
        self.lobo_abajo_3_pixmap = self.crear_pixmap(ruta_lobo_abajo_3)

        ruta_explosion = self.crear_ruta_sprite("explosion.png")
        self.explosion_pixmap = self.crear_pixmap(ruta_explosion)

        ruta_manzana = self.crear_ruta_sprite("manzana.png")
        ruta_manzana_burbuja = self.crear_ruta_sprite("manzana_burbuja.png")
        ruta_congelacion = self.crear_ruta_sprite("congelacion.png")
        ruta_congelacion_burbuja = self.crear_ruta_sprite(
            "congelacion_burbuja.png")

        self.manzana_burbuja_pixmap = self.crear_pixmap(ruta_manzana_burbuja)
        self.congelacion_burbuja_pixmap = self.crear_pixmap(
            ruta_congelacion_burbuja)
        self.congelacion_pixmap = self.crear_pixmap(ruta_congelacion)

        # Estos tres son íconos para así poder ponerlos en botones
        self.manzana_icon = QIcon(ruta_manzana)
        self.congelacion_icon = QIcon(ruta_congelacion)
        self.fondo_icon = QIcon(ruta_bloque_fondo)

    def crear_ruta_sprite(self, img):
        return os.path.join(self.ruta_sprites, img)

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

    # --------------------------------- COMBINADOS ----------------------------------------------
    def crear_combinados(self):
        self.conejo_pixmap = self.combinar_con_fondo(self.conejo_pixmap)

        self.conejo_derecha_1_pixmap = self.combinar_con_fondo(
            self.conejo_derecha_1_pixmap)
        self.conejo_derecha_2_pixmap = self.combinar_con_fondo(
            self.conejo_derecha_2_pixmap)
        self.conejo_derecha_3_pixmap = self.combinar_con_fondo(
            self.conejo_derecha_3_pixmap)
        self.ACR = [self.conejo_derecha_1_pixmap,
                    self.conejo_derecha_2_pixmap, self.conejo_derecha_3_pixmap]

        self.conejo_izquierda_1_pixmap = self.combinar_con_fondo(
            self.conejo_izquierda_1_pixmap)
        self.conejo_izquierda_2_pixmap = self.combinar_con_fondo(
            self.conejo_izquierda_2_pixmap)
        self.conejo_izquierda_3_pixmap = self.combinar_con_fondo(
            self.conejo_izquierda_3_pixmap)
        self.ACL = [self.conejo_izquierda_1_pixmap,
                    self.conejo_izquierda_2_pixmap, self.conejo_izquierda_3_pixmap]

        self.conejo_arriba_1_pixmap = self.combinar_con_fondo(
            self.conejo_arriba_1_pixmap)
        self.conejo_arriba_2_pixmap = self.combinar_con_fondo(
            self.conejo_arriba_2_pixmap)
        self.conejo_arriba_3_pixmap = self.combinar_con_fondo(
            self.conejo_arriba_3_pixmap)
        self.ACU = [self.conejo_arriba_1_pixmap,
                    self.conejo_arriba_2_pixmap, self.conejo_arriba_3_pixmap]

        self.conejo_abajo_1_pixmap = self.combinar_con_fondo(
            self.conejo_abajo_1_pixmap)
        self.conejo_abajo_2_pixmap = self.combinar_con_fondo(
            self.conejo_abajo_2_pixmap)
        self.conejo_abajo_3_pixmap = self.combinar_con_fondo(
            self.conejo_abajo_3_pixmap)
        self.ACD = [self.conejo_abajo_1_pixmap,
                    self.conejo_abajo_2_pixmap, self.conejo_abajo_3_pixmap]

        self.canon_arriba_pixmap = self.combinar_con_fondo(
            self.canon_arriba_pixmap)
        self.canon_abajo_pixmap = self.combinar_con_fondo(
            self.canon_abajo_pixmap)
        self.canon_derecha_pixmap = self.combinar_con_fondo(
            self.canon_derecha_pixmap)
        self.canon_izquierda_pixmap = self.combinar_con_fondo(
            self.canon_izquierda_pixmap)

        self.zanahoria_arriba_pixmap = self.combinar_con_fondo(
            self.zanahoria_arriba_pixmap)
        self.zanahoria_abajo_pixmap = self.combinar_con_fondo(
            self.zanahoria_abajo_pixmap)
        self.zanahoria_derecha_pixmap = self.combinar_con_fondo(
            self.zanahoria_derecha_pixmap)
        self.zanahoria_izquierda_pixmap = self.combinar_con_fondo(
            self.zanahoria_izquierda_pixmap)

        self.SALU = self.combinar_con_fondo(self.combinar_pixmap(
            self.congelacion_pixmap, self.lobo_arriba_1_pixmap))
        self.SALD = self.combinar_con_fondo(self.combinar_pixmap(
            self.congelacion_pixmap, self.lobo_abajo_1_pixmap))
        self.SALR = self.combinar_con_fondo(self.combinar_pixmap(
            self.congelacion_pixmap, self.lobo_derecha_1_pixmap))
        self.SALL = self.combinar_con_fondo(self.combinar_pixmap(
            self.congelacion_pixmap, self.lobo_izquierda_1_pixmap))

        self.lobo_derecha_1_pixmap = self.combinar_con_fondo(
            self.lobo_derecha_1_pixmap)
        self.lobo_derecha_2_pixmap = self.combinar_con_fondo(
            self.lobo_derecha_2_pixmap)
        self.lobo_derecha_3_pixmap = self.combinar_con_fondo(
            self.lobo_derecha_3_pixmap)
        self.ALR = [self.lobo_derecha_1_pixmap,
                    self.lobo_derecha_2_pixmap, self.lobo_derecha_3_pixmap]

        self.lobo_izquierda_1_pixmap = self.combinar_con_fondo(
            self.lobo_izquierda_1_pixmap)
        self.lobo_izquierda_2_pixmap = self.combinar_con_fondo(
            self.lobo_izquierda_2_pixmap)
        self.lobo_izquierda_3_pixmap = self.combinar_con_fondo(
            self.lobo_izquierda_3_pixmap)
        self.ALL = [self.lobo_izquierda_1_pixmap,
                    self.lobo_izquierda_2_pixmap, self.lobo_izquierda_3_pixmap]

        self.lobo_arriba_1_pixmap = self.combinar_con_fondo(
            self.lobo_arriba_1_pixmap)
        self.lobo_arriba_2_pixmap = self.combinar_con_fondo(
            self.lobo_arriba_2_pixmap)
        self.lobo_arriba_3_pixmap = self.combinar_con_fondo(
            self.lobo_arriba_3_pixmap)
        self.ALU = [self.lobo_arriba_1_pixmap,
                    self.lobo_arriba_2_pixmap, self.lobo_arriba_3_pixmap]

        self.lobo_abajo_1_pixmap = self.combinar_con_fondo(
            self.lobo_abajo_1_pixmap)
        self.lobo_abajo_2_pixmap = self.combinar_con_fondo(
            self.lobo_abajo_2_pixmap)
        self.lobo_abajo_3_pixmap = self.combinar_con_fondo(
            self.lobo_abajo_3_pixmap)
        self.ALD = [self.lobo_abajo_1_pixmap,
                    self.lobo_abajo_2_pixmap, self.lobo_abajo_3_pixmap]

        self.manzana_burbuja_pixmap = self.combinar_con_fondo(
            self.manzana_burbuja_pixmap)
        self.congelacion_burbuja_pixmap = self.combinar_con_fondo(
            self.congelacion_burbuja_pixmap)

        self.explosion_pixmap = self.combinar_con_fondo(self.explosion_pixmap)
        self.congelacion_pixmap = self.combinar_con_fondo(
            self.congelacion_pixmap)
