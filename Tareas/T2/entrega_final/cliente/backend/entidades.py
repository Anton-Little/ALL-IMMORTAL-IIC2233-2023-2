# Este archivo contiene las entitades que se mueven: ConejoChico, Lobo, Zanahoria
#  Canon (de zanahorias) y Bomba

from PyQt6.QtCore import QTimer

from parametros import (CANTIDAD_VIDAS, VELOCIDAD_CONEJO, VELOCIDAD_ZANAHORIA,
                        PORCENTAJE_RALENTIZACION, TIEMPO_BOMBA,
                        TIEMPO_ENTRE_DISPAROS)

from backend.temporizador import TemporizadorConPausa
from backend.laberintos import Laberinto

# Todas las entidades se mueven de la misma manera
#  Avanzan en una dirección hasta chocar.


class EntidadQueSeMueve():
    def __init__(self, pos: tuple, laberinto: Laberinto, velocidad: float):
        self.x, self.y = pos
        self.posicion_inicial = (self.x, self.y)
        self.laberinto = laberinto
        self.tiempo_movimiento_ms = int(1000/velocidad)

        self.caracter_tapado = "-"
        self.caracter_identidad = laberinto.at(pos)[0]

        self.moviendose = False
        # Lo que no es una casilla caminable será una colisión
        self.caracteres_caminables = ["-", "E", "BM", "BC"]

        self.temporizador_moverse = QTimer()
        self.temporizador_moverse.timeout.connect(self.moverse)

    def iniciar_movimiento(self, direccion):
        if self.moviendose:
            # Se intentó empezar un movimiento, pero ya se estaba moviendo
            return

        self.temporizador_moverse.start(self.tiempo_movimiento_ms)
        self.moviendose = True
        self.direccion = direccion

        self.laberinto.set(self.caracter, self.posicion)

    def puede_dar_un_paso(self, laberinto):
        nueva_pos = self.sumar_vectores(self.posicion, self.direccion)

        if not laberinto.contiene_posicion(nueva_pos):
            return False

        destino = laberinto.at(nueva_pos)

        return (destino in self.caracteres_caminables)

    def moverse_en_laberinto(self):
        self.laberinto.set(self.caracter_tapado, self.posicion)

        self.x += self.direccion[0]
        self.y += self.direccion[1]

        self.caracter_tapado = self.laberinto.at(self.posicion)
        self.laberinto.set(self.caracter, self.posicion)

    def moverse(self):
        if not self.moviendose:
            return

        if not self.puede_dar_un_paso(self.laberinto):
            nueva_pos = self.sumar_vectores(self.posicion, self.direccion)

            if self.laberinto.contiene_posicion(nueva_pos):
                self.manejar_colision(self.laberinto.at(nueva_pos))
            else:
                self.manejar_colision([None])

            return

        self.moverse_en_laberinto()

        # Muyyyyy QOL
        '''
        if(not self.puede_dar_un_paso(self.laberinto)):
            self.moviendose = False
            self.temporizador_moverse.stop()
            print("Ufff hubiera chocado, menos mal me detení")
        '''

    def manejar_colision(self, c: str):
        self.moviendose = False
        self.temporizador_moverse.stop()

    def kill(self):
        self.moviendose = False
        self.temporizador_moverse.stop()
        self.temporizador_moverse.deleteLater()

    # Devuelve el porcentaje del temporizador que ha transcurrido
    # 0%   -> No se esta moviendo
    # 99%  -> Apunto de acabarse el temporizador
    def porcentaje(self):
        if self.moviendose == False:
            return 0

        tiempo_restante = self.temporizador_moverse.remainingTime()
        porcentaje_restante = tiempo_restante / self.tiempo_movimiento_ms
        porcentaje_transcurrido = 1 - porcentaje_restante

        return round(porcentaje_transcurrido, 2)

    def es_conejo(c: str):
        if len(c) < 3:
            return c == "C"

        return c[1] == "C"

    def es_lobo(c: str):
        if len(c) < 3:
            return c[0] == "L"

        return c[:2] == "AL" or c[:3] == "SAL"

    def es_zanahoria(c: str):
        if len(c) < 3:
            return c == "Z"
        return c[1] == "Z"

    CHR_DIR = {(+1, 0): "R", (-1, 0): "L", (0, +1): "D", (0, -1): "U"}

    @property
    def caracter(self):
        if self.direccion == (0, 0):
            return self.caracter_identidad

        caracter_direccion = EntidadQueSeMueve.CHR_DIR[self.direccion]
        return 'A' + self.caracter_identidad + caracter_direccion
        # Ejemplos:
        # lobo horizontal moviendose a la derecha: ALR
        # Conejo moviendose hacia arriba ACU

    @property
    def posicion(self):
        return (self.x, self.y)

    def sumar_vectores(self, a, b):
        return (a[0] + b[0], a[1] + b[1])


class ConejoChico(EntidadQueSeMueve):
    def __init__(self, laberinto: Laberinto):
        pos = laberinto.posiciones_de('C')[0]

        self.vidas = CANTIDAD_VIDAS

        super().__init__(pos, laberinto, VELOCIDAD_CONEJO)

        self.immortal = False
        self.caracteres_caminables.extend(["SNW", "EXP"])

    def init_senales(self, senal_terminar_juego, senal_conejo_en_S):
        self.senal_terminar_juego = senal_terminar_juego
        self.senal_conejo_en_S = senal_conejo_en_S

    def manejar_colision(self, c: str):
        if EntidadQueSeMueve.es_lobo(c) or EntidadQueSeMueve.es_zanahoria(c):
            if self.vidas > 1:
                self.perder_vida()
            else:
                self.senal_terminar_juego.emit()
        elif c == "S":
            self.senal_conejo_en_S.emit()
        else:
            self.laberinto.set(self.caracter_identidad, self.posicion)
            super().manejar_colision(c)

    def perder_vida(self):
        self.laberinto.set('-', self.posicion)

        self.x, self.y = self.posicion_inicial

        if not self.immortal:
            self.vidas -= 1

        self.laberinto.set(self.caracter, self.posicion)


class Lobo(EntidadQueSeMueve):
    velocidad_lobo = 3.14  # Variable de la clase

    def __init__(self, laberinto, posicion):
        caracter = laberinto.at(posicion)

        super().__init__(posicion, laberinto, Lobo.velocidad_lobo)

        if caracter == "LH":
            self.horizontal = True
            self.direccion = (+1, 0)
        else:  # Lobo vertical
            self.horizontal = False
            self.direccion = (0, -1)

        self.caracteres_caminables.append("SNW")
        self.iniciar_movimiento(self.direccion)

    def init_senales(self, senal_colisione_con_conejo, senal_lobo_murio):
        self.senal_colisione_con_conejo = senal_colisione_con_conejo
        self.senal_lobo_murio = senal_lobo_murio

    def manejar_colision(self, c: str):
        if EntidadQueSeMueve.es_conejo(c):
            self.senal_colisione_con_conejo.emit(self.caracter)
            return
        elif Bomba.es_explosion(c):
            self.senal_lobo_murio.emit(self)
            self.laberinto.set(self.caracter_tapado, self.posicion)
            self.kill()

        self.direccion = (-self.direccion[0], -self.direccion[1])

    # No es buena idea aquí usar una property,
    #   pues tendría que hacerlo desde la clase padre
    def modificar_caracter_tapado(self, c):
        if Bomba.es_congelacion(c):
            self.congelar()

        self.caracter_tapado = c

    # Overload con el único propósito de interacción nieve/lobo
    def moverse(self):
        super().moverse()

        if Bomba.es_congelacion(self.caracter_tapado):
            self.congelar()

    def congelar(self):
        self.ralentizar()
        self.laberinto.set("S" + self.caracter, self.posicion)

    # No acumulable
    def ralentizar(self):
        self.temporizador_moverse.stop()

        self.velocidad_lobo = Lobo.velocidad_lobo * PORCENTAJE_RALENTIZACION
        self.tiempo_movimiento_ms = int(1000/self.velocidad_lobo)

        self.temporizador_moverse.start(self.tiempo_movimiento_ms)


class Zanahoria(EntidadQueSeMueve):

    def __init__(self, laberinto, posicion, direccion):
        super().__init__(posicion, laberinto, VELOCIDAD_ZANAHORIA)

        self.direccion = direccion
        self.caracter_identidad = "Z"
        self.muerta = False

        self.iniciar_movimiento(self.direccion)

    def init_senales(self, senal_colisione_con_conejo):
        self.senal_colisione_con_conejo = senal_colisione_con_conejo

    def manejar_colision(self, c: str):
        if EntidadQueSeMueve.es_conejo(c):
            self.senal_colisione_con_conejo.emit(self.caracter)
            return

        self.muerta = True
        self.laberinto.set(self.caracter_tapado, self.posicion)

        super().manejar_colision(c)


class Canon:

    DIR_CANON = {"CU": (0, -1), "CD": (0, 1), "CR": (1, 0), "CL": (-1, 0)}

    def __init__(self, laberinto, posicion):
        self.laberinto = laberinto
        self.posicion = posicion

        self.caracter = laberinto.at(posicion)

        self.tiempo_diparo_ms = TIEMPO_ENTRE_DISPAROS*1000

        self.direccion_disparo = Canon.DIR_CANON[self.caracter]

    def init_senales(self, senal_colisione_con_conejo):
        self.senal_colisione_con_conejo = senal_colisione_con_conejo

    def disparar(self):
        pos_z = (self.posicion[0]+self.direccion_disparo[0],
                 self.posicion[1]+self.direccion_disparo[1])

        c = self.laberinto.at(pos_z)
        if c == "-":
            z = Zanahoria(self.laberinto, pos_z, self.direccion_disparo)
            self.laberinto.set(z.caracter, (z.x, z.y))
            return z
        elif EntidadQueSeMueve.es_conejo(c):
            print("Zanahoria nacio en conejo")
            self.senal_colisione_con_conejo.emit("Z")
            return None
        else:
            # Se intento disparar una zanahoria, pero el lugar estaba ocupado
            return None

    def es_canon(c: str) -> bool:
        return c in Canon.DIR_CANON.keys()

# Representa la bomba ya colocada, es decir en el tablero


class Bomba():

    def __init__(self, laberinto: Laberinto, caracter: str, posicion: tuple,
                 conejo: ConejoChico, senal_corregir_lobo):
        self.laberinto = laberinto
        self.posicion = posicion
        self.caracter = caracter
        self.conejo = conejo
        self.senal_corregir_lobo = senal_corregir_lobo

        self.duracion_ms = TIEMPO_BOMBA*1000
        self.temporizador = TemporizadorConPausa()
        self.temporizador.conectar(self.limpiar)

        self.celdas_marcadas = []

        self.explotando = False

    def marcar(self, xy: tuple):
        c = self.laberinto.at(xy)
        self.celdas_marcadas.append(xy)

        if EntidadQueSeMueve.es_lobo(c):
            self.senal_corregir_lobo.emit(xy, self.caracter)
            return

        if EntidadQueSeMueve.es_conejo(c):
            self.conejo.caracter_tapado = self.caracter
            return

        self.laberinto.set(self.caracter, xy)

    def marcar_en_dirección(self, direccion):
        x, y = self.posicion
        while self.laberinto.contiene_posicion((x, y)):
            c = self.laberinto.at((x, y))

            if c == "P" or Canon.es_canon(c):
                break

            self.marcar((x, y))
            x += direccion[0]
            y += direccion[1]

    # Se marca el tablero en 4 direcciones
    def explosion(self):
        self.marcar_en_dirección((0, +1))
        self.marcar_en_dirección((0, -1))
        self.marcar_en_dirección((+1, 0))
        self.marcar_en_dirección((-1, 0))

        self.temporizador.iniciar(self.duracion_ms)
        self.explotando = True

    def limpiar(self):

        for pos in self.celdas_marcadas:
            c = self.laberinto.at(pos)

            if EntidadQueSeMueve.es_lobo(c):
                self.senal_corregir_lobo.emit(pos, '-')
                continue

            if EntidadQueSeMueve.es_conejo(c):
                self.conejo.caracter_tapado = "-"
                continue

            self.laberinto.set('-', pos)

        self.temporizador.detener()  # al cambiar de nivel se matan las bombas
        self.explotando = False

    def kill(self):
        self.temporizador.detener()
        self.temporizador.borrar()
        self.explotando = False

    def es_explosion(c: str) -> bool:
        return c == "EXP"

    def es_congelacion(c: str) -> bool:
        return c == "SNW"
