# Clase encargada de administrar la lógica del juego
from PyQt6.QtCore import QObject, pyqtSignal, QTimer
from collections import namedtuple

import os

CANTIDAD_VIDAS = 3
TIEMPO_ENTRE_DISPAROS = 3000
VELOCIDAD_CONEJO = 10
velocidad_lobo = 5

DURACION_NIVEL_INICIAL = 15
VELOCIDAD_ZANAHORIA = 8

FPS = 20

# Todas las entidades se mueven de la misma manera
#  Avanzan en una dirección hasta chocar.
class EntidadQueSeMueve():
    def __init__(self, pos, laberinto, velocidad):
        self.x, self.y = pos
        self.posicion_inicial = (self.x, self.y)
        self.laberinto = laberinto
        self.tiempo_movimiento_ms = int(1000/velocidad)

        self.caracter = laberinto.at(pos)

        self.moviendose = False

        self.temporizador_moverse = QTimer()
        self.temporizador_moverse.timeout.connect(self.moverse)
        
    def iniciar_movimiento(self, direccion):
        if self.moviendose:
            print("Intente empezar un movimiento, pero yo ya me estaba moviendo")
            return

        self.temporizador_moverse.start(self.tiempo_movimiento_ms)
        self.moviendose = True
        self.direccion = direccion
    
    def puede_dar_un_paso(self, laberinto):
        nueva_pos = (self.x + self.direccion[0], self.y + self.direccion[1])

        if not laberinto.contiene_posicion(nueva_pos):
            return False

        destino = laberinto.at(nueva_pos)

        return (destino in ["-", "S"])
    
    def moverse_en_laberinto(self):
        self.laberinto.set('-', (self.x, self.y))

        self.x += self.direccion[0]
        self.y += self.direccion[1]

        self.laberinto.set(self.caracter, (self.x, self.y))

    def moverse(self):
        if not self.moviendose:
            return

        if not self.puede_dar_un_paso(self.laberinto):
            # I really dislike having to clone code
            nueva_pos = (self.x + self.direccion[0], self.y + self.direccion[1]) 
            self.manejar_colision(self.laberinto.at(nueva_pos))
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

    '''
    @property
    def posicion(self):
        return (self.x, self.y)
    '''

class ConejoChico(EntidadQueSeMueve):
    def __init__(self, laberinto):
        pos = laberinto.posicion_de('C')

        self.vidas = CANTIDAD_VIDAS

        super().__init__(pos, laberinto, VELOCIDAD_CONEJO)

    def init_senales(self, senal_terminar_juego):
        self.senal_terminar_juego = senal_terminar_juego

    def manejar_colision(self, c: str):
        if c[0] in ["L", "Z"]:
            if self.vidas > 1:
                self.perder_vida()
            else:
                self.senal_terminar_juego.emit()
        else:
            super().manejar_colision(c)

    def perder_vida(self):
        self.laberinto.set('-', (self.x, self.y))

        self.x, self.y = self.posicion_inicial
        self.vidas -= 1

        self.laberinto.set(self.caracter, (self.x, self.y))



class Lobo(EntidadQueSeMueve):
    def __init__(self, laberinto, posicion):
        super().__init__(posicion, laberinto, velocidad_lobo)
    
        if self.caracter == "LH":
            self.horizontal = True
            self.direccion = (+1, 0)
        else: # Lobo vertical
            self.horizontal = False
            self.direccion = (0, -1)

        self.iniciar_movimiento(self.direccion)

    def init_senales(self, senal_colisione_con_conejo):
        self.senal_colisione_con_conejo = senal_colisione_con_conejo

    def manejar_colision(self, c: str):
        if c == "C":
            self.senal_colisione_con_conejo.emit(self.caracter)
            return

        self.direccion = (-self.direccion[0], -self.direccion[1])

class Zanahoria(EntidadQueSeMueve):

    CARACTERES = {(+1, 0): "ZR", (-1, 0): "ZL", (0, +1): "ZD", (0, -1): "ZU"}
    def __init__(self, laberinto, posicion, direccion):
        super().__init__(posicion, laberinto, VELOCIDAD_ZANAHORIA)

        self.direccion = direccion
        self.caracter = Zanahoria.CARACTERES[self.direccion]
        self.muerta = False

        self.iniciar_movimiento(self.direccion)

    def init_senales(self, senal_colisione_con_conejo):
        self.senal_colisione_con_conejo = senal_colisione_con_conejo


    def manejar_colision(self, c: str):
        if c == "C":
            self.senal_colisione_con_conejo.emit(self.caracter)
            return

        self.muerta = True
        self.laberinto.set('-', (self.x, self.y))

        super().manejar_colision(c)

        
class Canon:

    DIRECCIONES_CANON = {"CU": (0, -1), "CD": (0, 1), "CR": (1, 0), "CL": (-1, 0)}
    def __init__(self, laberinto, posicion):
        self.laberinto = laberinto
        self.posicion = posicion

        self.caracter = laberinto.at(posicion)

        self.tiempo_diparo_ms = TIEMPO_ENTRE_DISPAROS

        self.direccion_disparo = Canon.DIRECCIONES_CANON[self.caracter]

    def init_senales(self, senal_colisione_con_conejo):
        self.senal_colisione_con_conejo = senal_colisione_con_conejo


    def disparar(self):
        pos_zanahoria = (self.posicion[0]+self.direccion_disparo[0], self.posicion[1]+self.direccion_disparo[1])

        c = self.laberinto.at(pos_zanahoria)
        if c == "-":
            z = Zanahoria(self.laberinto, pos_zanahoria, self.direccion_disparo)
            self.laberinto.set(z.caracter, (z.x, z.y))
            return z
        elif c == "C":
            print("Zanahoria nacio en conejo")
            self.senal_colisione_con_conejo.emit("Z")
            return None
        else:
            print("Se intento disparar una zanahoria, pero el lugar estaba ocupado por", c)
            return None

# Guarda el laberinto y permite modificarlo, 
#  solo se usa una instancia de esta clase en el juego a la vez
class Laberinto:
    def __init__(self, tablero, estatico = False):
        self.tablero = tablero

        self.alto = len(tablero)
        self.ancho = len(tablero[0])

        self.laberinto_inicial = self
        if not estatico:
            self.laberinto_inicial = Laberinto(self.copia_tablero(tablero), True)

    # Devuelve la posición de la primera instancia que encuentra del caracter
    def posicion_de(self, caracter):
        for y in range(len(self.tablero)):
            if caracter in self.tablero[y]:
                x = self.tablero[y].index(caracter)

                return (x, y)

        return None
    
    def contiene_posicion(self, xy):
        x, y = xy

        valid_y = 0 <= y < self.alto
        valid_x = 0 <= x < self.ancho

        if valid_x and valid_y:
            return True

        return False
    
    def at(self, xy):
        return self.tablero[xy[1]][xy[0]]

    def set(self, caracter, xy):
        x, y = xy
        self.tablero[y][x] = caracter

    def copia_tablero(self, tablero):
        copia = []

        for y in range(len(tablero)):
            fila = []
            for x in range(len(tablero[0])):
                fila.append(tablero[y][x])

            copia.append(fila)

        return copia



    # Gracias Tarea 1
    def imprimir_tablero(self):
        tablero = self.tablero

        filas = len(tablero)
        columnas = len(tablero[0])
        tablero = [[str(x) for x in y] for y in tablero]
        tablero_largo = [[len(x) for x in y] for y in tablero]
        max_largo = max([max(x) for x in tablero_largo]) + 2
        tablero_ajustado = [
            [f"{' '*(max_largo - len(x))}{x}" for x in y] for y in tablero]

        columnas_ = " " * max_largo
        for indice in range(columnas):
            indice = str(indice)
            columnas_ += f"{' '*(max_largo - len(indice))}{indice}"

        print(columnas_)
        for indice in range(filas):
            indice = str(indice)
            fila = f"{' '*(max_largo - len(indice))}{indice}"

            fila += " " + "".join(tablero_ajustado[int(indice)])
            print(fila)
        print()
        
    
# Clase que se encarga de cargar laberintos desde un archivo
class CargadorDeLaberintos:

    def __init__(self):
        pass

    def tablero_desde_lineas(self, splits):
        tablero = []

        for linea in splits:
            fila = linea.split(",")[:16]
            tablero.append(fila)

        return tablero

    def cargar_laberinto(self, nombre):
        ruta_laberinto = os.path.join("entrega_final", "assets", "laberintos", nombre) # TODO: LOOK
        
        print("What if tablero name does not exist!?")
        nuevo_tablero = []
        with open(ruta_laberinto) as file:
            data = file.read()
            lineas = data.split("\n")[:16]

            nuevo_tablero = self.tablero_desde_lineas(lineas)

        return nuevo_tablero

class BackendJuego(QObject):

    senal_actualizar_estado_partida = pyqtSignal(int, int)
    senal_actualizar_laberinto = pyqtSignal(list)
    senal_mostrar_termino_juego = pyqtSignal()

    senal_colisione_con_conejo = pyqtSignal(str)
    senal_terminar_juego = pyqtSignal()

    

    def __init__(self):
        super().__init__()

        self.cargador = CargadorDeLaberintos()
        self.senal_terminar_juego.connect(self.terminar_juego)

        self.historial_teclas = []
    
    def procesar_nuevo_nivel(self, nombre_nivel: str): # TODO: Fix up
        self.laberinto = Laberinto(self.cargador.cargar_laberinto(nombre_nivel))

        self.conejo = ConejoChico(self.laberinto)
        self.senal_colisione_con_conejo.connect(self.conejo.manejar_colision)

        self.conejo.init_senales(self.senal_terminar_juego)

        self.crear_entidades()

        self.nuevo_nivel_senales()

    def nuevo_nivel_senales(self):
        self.senal_actualizar_laberinto.emit(self.laberinto.tablero)
        
        self.timertemp = QTimer()
        self.timertemp.timeout.connect(self.emitir_actualizacion)
        self.timertemp.start(1000//FPS) # FPS!!!

        self.temporizador_juego = QTimer()
        self.temporizador_juego.setSingleShot(True)
        self.temporizador_juego.timeout.connect(self.senal_terminar_juego.emit)
        self.temporizador_juego.start(DURACION_NIVEL_INICIAL*1000)



    '''
    NIVELES = {1: "tablero_1.txt", 2: "tablero_2.txt", 3: "tablero_3.txt"}
    def ir_a_nivel(self, nivel):
        self.procesar_nuevo_nivel(BackendJuego.NIVELES[nivel])
    '''

    def emitir_actualizacion(self):
        self.senal_actualizar_estado_partida.emit(self.temporizador_juego.remainingTime()//1000, self.conejo.vidas)
        self.senal_actualizar_laberinto.emit(self.laberinto.tablero)

    def crear_entidades(self): # =(
        self.lobos = []
        self.canones = []
        self.zanahorias = []

        for y in range(self.laberinto.alto):
            for x in range(self.laberinto.ancho):
                pos = (x, y)
                c = self.laberinto.at(pos)

                if c in ["LH", "LV"]:
                    lobito = Lobo(self.laberinto, pos)
                    lobito.init_senales(self.senal_colisione_con_conejo)
                    self.lobos.append(lobito)
                elif c in Canon.DIRECCIONES_CANON.keys():
                    canon = Canon(self.laberinto, pos)
                    canon.init_senales(self.senal_colisione_con_conejo)
                    self.canones.append(canon)

        self.timer_canones = QTimer()
        self.timer_canones.timeout.connect(self.actualizar_canones)
        self.timer_canones.start(TIEMPO_ENTRE_DISPAROS)


    def actualizar_canones(self):
        for canon in self.canones:
            z = canon.disparar()
            if type(z) is not Zanahoria:
                continue

            z.init_senales(self.senal_colisione_con_conejo)

            self.zanahorias.append(z)

        # Quizas no debería ir aquí pero oh well
        matar = [z for z in self.zanahorias if z.muerta]

        for z in matar:
            self.zanahorias.remove(z)

    # --------------------- Llamados por señales ------------------------

    def terminar_juego(self):
        self.temporizador_juego.stop()

        self.senal_mostrar_termino_juego.emit()


    DIRECCIONES = {'D': (1, 0), 'A': (-1, 0), 'W': (0, -1), 'S': (0, 1)}
    def procesar_tecla(self, tecla):
        
        if tecla in BackendJuego.DIRECCIONES.keys():
            print(tecla, "procesada")
            self.conejo.iniciar_movimiento(BackendJuego.DIRECCIONES[tecla])

        self.historial_teclas.append(tecla)

    