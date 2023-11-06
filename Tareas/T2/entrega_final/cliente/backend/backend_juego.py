# Clase encargada de administrar la lógica del juego
from PyQt6.QtCore import QObject, pyqtSignal, QTimer

import os

CANTIDAD_VIDAS = 3
TIEMPO_ENTRE_DISPAROS = 3000
VELOCIDAD_CONEJO = 10
VELOCIDAD_LOBO_INICIAL = 5
PONDERADORES_LABERINTO = [1, 0.9, 0.8]
TIEMPO_BOMBA = 5

DURACION_NIVEL_INICIAL = 120
VELOCIDAD_ZANAHORIA = 8

FPS = 30

# Temporizador que permite pausar
class TemporizadorConPausa():

    def __init__(self):
        self.temporizador = QTimer()
        self.ms_transcurridos = 0

        self.terminando_incompleto = False

    def conectar(self, funcion):
        self.funcion = funcion
        self.temporizador.timeout.connect(funcion)

    def iniciar(self, duracion_ms: int):
        self.duracion_ms = duracion_ms
        self.temporizador.start(duracion_ms)

    def detener(self):
        self.temporizador.stop()

    def borrar(self):
        self.temporizador.deleteLater()

    def tiempo_restante_ms(self):
        return self.temporizador.remainingTime()

    # -----------------------------------------------------------

    def pausar(self):
        self.ms_restantes = self.temporizador.remainingTime()
        self.temporizador.stop()
        #print(f"> Pausado con {self.ms_restantes} ms restantes")

    def reanudar(self):
        if self.temporizador.isActive():
            return

        if not self.terminando_incompleto:
            self.temporizador.timeout.connect(self.terminar_incompleto)

        self.temporizador.start(self.ms_restantes)
        self.terminando_incompleto = True
        #print(f"> Reanudado con {self.ms_restantes} ms restantes")

    def terminar_incompleto(self):
        self.temporizador.start(self.duracion_ms)
        self.temporizador.timeout.disconnect(self.terminar_incompleto)

        self.terminando_incompleto = False


# Guarda el laberinto y permite modificarlo, 
#  solo se usa una instancia de esta clase en el juego a la vez
class Laberinto:
    def __init__(self, tablero):
        self.tablero = tablero

        self.alto = len(tablero)
        self.ancho = len(tablero[0])

    # Devuelve las posiciónes del caracter en el tablero
    def posiciones_de(self, caracter: str) -> list:
        posiciones = []

        for y in range(self.alto):
            for x in range(self.ancho):
                c = self.tablero[y][x]
                if c == caracter:
                    posiciones.append((x, y))

        return posiciones
    
    def contiene_posicion(self, xy: tuple) -> bool:
        x, y = xy

        valid_y = 0 <= y < self.alto
        valid_x = 0 <= x < self.ancho

        if valid_x and valid_y:
            return True

        return False
    
    def at(self, xy: tuple) -> str:
        return self.tablero[xy[1]][xy[0]]

    def set(self, caracter: str, xy: tuple):
        x, y = xy
        self.tablero[y][x] = caracter

    def copia_tablero(self) -> list:
        copia = []

        for y in range(len(self.tablero)):
            fila = []
            for x in range(len(self.tablero[0])):
                fila.append(self.tablero[y][x])

            copia.append(fila)

        return copia

    # Gracias Tarea 1
    def imprimir_tablero(self):
        self.tablero = tablero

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

        nuevo_tablero = []
        with open(ruta_laberinto) as file:
            data = file.read()
            lineas = data.split("\n")[:16]

            nuevo_tablero = self.tablero_desde_lineas(lineas)

        return nuevo_tablero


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

        porcentaje_restante = self.temporizador_moverse.remainingTime() / self.tiempo_movimiento_ms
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
    velocidad_lobo = 3.14 # Variable de la clase

    def __init__(self, laberinto, posicion):
        caracter = laberinto.at(posicion)

        super().__init__(posicion, laberinto, Lobo.velocidad_lobo)
    
        if caracter == "LH":
            self.horizontal = True
            self.direccion = (+1, 0)
        else: # Lobo vertical
            self.horizontal = False
            self.direccion = (0, -1)

        self.caracteres_caminables.append("SNW")
        self.iniciar_movimiento(self.direccion)

    def init_senales(self, senal_colisione_con_conejo, senal_mori):
        self.senal_colisione_con_conejo = senal_colisione_con_conejo
        self.senal_mori = senal_mori

    def manejar_colision(self, c: str):
        if EntidadQueSeMueve.es_conejo(c):
            self.senal_colisione_con_conejo.emit(self.caracter)
            return
        elif Bomba.es_explosion(c):
            self.laberinto.set('-', self.posicion)
            self.senal_mori.emit(self)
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

        self.velocidad_lobo = Lobo.velocidad_lobo * 0.75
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
        elif EntidadQueSeMueve.es_conejo(c):
            print("Zanahoria nacio en conejo")
            self.senal_colisione_con_conejo.emit("Z")
            return None
        else:
            #print("Se intento disparar una zanahoria, pero el lugar estaba ocupado por", c)
            return None
        
    def es_canon(c: str) -> bool:
        return c in Canon.DIRECCIONES_CANON.keys()


class Bomba():
    
    def __init__(self, laberinto: Laberinto, caracter: str, posicion: tuple, senal_corregir_lobo):
        self.laberinto = laberinto
        self.posicion = posicion
        self.caracter = caracter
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

            self.laberinto.set('-', pos)

        self.temporizador.detener() # al cambiar de nivel se matan las bombas
        self.explotando = False

    def kill(self):
        self.temporizador.detener()
        self.temporizador.borrar()
        self.explotando = False

    def es_explosion(c: str) -> bool:
        return c == "EXP"
    
    def es_congelacion(c: str) -> bool:
        return c == "SNW"


class BackendJuego(QObject):
    senal_actualizar_inventario = pyqtSignal(list)
    senal_actualizar_estado_partida = pyqtSignal(int, str)
    senal_actualizar_laberinto = pyqtSignal(list, list)
    senal_mostrar_termino_juego = pyqtSignal()
    senal_juego_terminado_bien = pyqtSignal()
    
    senal_lobo_murio = pyqtSignal(Lobo)
    senal_corregir_lobo = pyqtSignal(tuple, str)

    senal_colisione_con_conejo = pyqtSignal(str)
    senal_conejo_en_S = pyqtSignal()
    senal_terminar_juego = pyqtSignal()

    def __init__(self):
        print("Instancia de BackendJuego creada")
        super().__init__()

        self.cargador = CargadorDeLaberintos()

        # Señales propias del backend
        self.senal_terminar_juego.connect(self.terminar_juego)
        self.senal_conejo_en_S.connect(self.nivel_completado)
        self.senal_corregir_lobo.connect(self.corregir_lobo)
        self.senal_lobo_murio.connect(self.lobo_murio)

        self.historial_teclas = []
        self.juego_pausado = False
    
    def crear_nuevo_nivel(self, nombre_nivel: str):
        self.inventario = []
        self.laberinto = Laberinto(self.cargador.cargar_laberinto(nombre_nivel))

        self.conejo = ConejoChico(self.laberinto)
        self.senal_colisione_con_conejo.connect(self.conejo.manejar_colision)
        self.conejo.init_senales(self.senal_terminar_juego, self.senal_conejo_en_S)

        self.crear_entidades()
        self.bombas = []

    def nuevo_nivel_senales(self):
        self.senal_actualizar_laberinto.emit(self.laberinto.tablero, [[0]*16]*16)
        self.senal_actualizar_inventario.emit(self.inventario)
        
        self.temporizador_refrescar = QTimer()
        self.temporizador_refrescar.timeout.connect(self.emitir_actualizacion)
        self.temporizador_refrescar.start(1000//FPS) # FPS!!!

        self.temporizador_juego = TemporizadorConPausa()
        self.temporizador_juego.conectar(self.senal_terminar_juego.emit)
        self.temporizador_juego.iniciar(int(self.duracion_nivel)*1000)

    def set_constantes_nivel(self):
        # Nivel 1
        duracion = DURACION_NIVEL_INICIAL
        velocidad_lobo = VELOCIDAD_LOBO_INICIAL

        for i in range(0, self.nivel):
            duracion *= PONDERADORES_LABERINTO[i]
            velocidad_lobo /= PONDERADORES_LABERINTO[i]

        self.duracion_nivel = duracion
        self.velocidad_lobo = velocidad_lobo


    NIVELES = {1: "tablero_testeo.txt", 2: "tablero_2.txt", 3: "tablero_3.txt"}
    def ir_a_nivel(self, nivel):
        self.nivel = nivel
        self.set_constantes_nivel()

        self.crear_nuevo_nivel(BackendJuego.NIVELES[nivel])

        self.nuevo_nivel_senales()
    
    def tablero_porcentajes(self):
        tablero = []

        for y in range(16):
            tablero.append([0]*16)

        cx, cy = self.conejo.posicion
        tablero[cy][cx] = self.conejo.porcentaje()

        for lobo in self.lobos:
            x,y = lobo.posicion
            tablero[y][x] = lobo.porcentaje()

        return tablero

    def crear_entidades(self):
        Lobo.velocidad_lobo = self.velocidad_lobo

        self.lobos = []
        self.canones = []
        self.zanahorias = []

        for y in range(self.laberinto.alto):
            for x in range(self.laberinto.ancho):
                pos = (x, y)
                c = self.laberinto.at(pos)

                if c in ["LH", "LV"]:
                    lobito = Lobo(self.laberinto, pos)
                    lobito.init_senales(self.senal_colisione_con_conejo, self.senal_lobo_murio)
                    self.lobos.append(lobito)
                elif Canon.es_canon(c):
                    canon = Canon(self.laberinto, pos)
                    canon.init_senales(self.senal_colisione_con_conejo)
                    self.canones.append(canon)

        self.entidades = []
        self.entidades.append(self.conejo)
        for lobo in self.lobos:
            self.entidades.append(lobo)

        self.temporizador_canones = TemporizadorConPausa()
        self.temporizador_canones.conectar(self.actualizar_canones)
        self.temporizador_canones.iniciar(TIEMPO_ENTRE_DISPAROS)

    def actualizar_canones(self):
        for canon in self.canones:
            z = canon.disparar()
            if type(z) is not Zanahoria:
                continue

            z.init_senales(self.senal_colisione_con_conejo)

            self.zanahorias.append(z)
            self.entidades.append(z)

        # Quizas no debería ir aquí pero oh well
        matar = [z for z in self.zanahorias if z.muerta]

        for z in matar:
            self.entidades.remove(z)
            self.zanahorias.remove(z)

    # Borra toda la información del nivel
    def destruir_nivel(self):
        
        for e in self.entidades:
            e.kill()

        for b in self.bombas:
            b.kill()

        self.temporizador_juego.detener()
        self.temporizador_juego.borrar()
        self.temporizador_refrescar.stop()
        self.temporizador_refrescar.deleteLater()
        self.temporizador_canones.detener()
        self.temporizador_canones.borrar()

        self.laberinto = None

    def intentar_agarrar_bomba(self):
        item_conejo = self.conejo.caracter_tapado

        if item_conejo in ["BM", "BC"]:
            self.conejo.caracter_tapado = "-"

            self.agregar_a_inventario(item_conejo)
            

    def agregar_a_inventario(self, elemento):
        self.inventario.append(elemento)
        self.senal_actualizar_inventario.emit(self.inventario[:]) # Envía una copia

    def remover_de_inventario(self, indice):  
        i2 = []
        for i in range(len(self.inventario)):
            if i == indice:
                continue
            i2.append(self.inventario[i])
        self.inventario = i2
        self.senal_actualizar_inventario.emit(self.inventario)

    def cheat_matar_todos(self):
        print("> Cheat K-I-L activado <")

        a_matar = self.lobos[:]
        for lobo in a_matar:
            self.laberinto.set(lobo.caracter_tapado, lobo.posicion)

            lobo.kill()
            self.lobos.remove(lobo)
            self.entidades.remove(lobo)

        a_matar2 = self.zanahorias[:]
        for z in a_matar2:
            self.laberinto.set(z.caracter_tapado, z.posicion)

            z.muerta = True
            z.kill()
            self.zanahorias.remove(z)
            self.entidades.remove(z)

    def cheat_vidas_infinitas(self):
        print("> Cheat I-N-F activado <")
        self.conejo.immortal = True


    def revisar_cheats(self):
        if len(self.historial_teclas) < 3:
            return

        ultimos_3 = "".join([str(c) for c in self.historial_teclas[-3:]])
        if ultimos_3 == "KIL":
            self.cheat_matar_todos()
        elif ultimos_3 == "INF":
            self.cheat_vidas_infinitas()


    # ------------------------ Llamados por señales --------------------------

    def emitir_actualizacion(self):
        vidas_txt = str([self.conejo.vidas, "INFINITY!!!"][self.conejo.immortal])
        self.senal_actualizar_estado_partida.emit(self.temporizador_juego.tiempo_restante_ms()//1000, vidas_txt)

        tablero = self.laberinto.copia_tablero()
        tablero_porcentajes = self.tablero_porcentajes()

        self.senal_actualizar_laberinto.emit(tablero, tablero_porcentajes)

    def nivel_completado(self):
        print("Nivel completado, en el futuro, le mandaría cosas al servidor")
        self.destruir_nivel()

        if self.nivel == 3:
            self.senal_juego_terminado_bien.emit()
            return

        self.ir_a_nivel(self.nivel+1)

    def terminar_juego(self):
        self.destruir_nivel()

        self.senal_mostrar_termino_juego.emit()

    def lobo_murio(self, lobo):
        self.lobos.remove(lobo)
        self.entidades.remove(lobo)
        
        print("Murio un lobo, en el fúturo cambiaría el puntaje")


    # Son las 2AM no se por que estoy corrigiendo este bug en vez de hacer networking
    def corregir_lobo(self, pos: tuple, caracter: str):
        for lobo in self.lobos:
            if lobo.posicion == pos:
                lobo.modificar_caracter_tapado(caracter)
                return

    def colocar_bomba(self, index_bomba, yx):
        caracter = self.inventario[index_bomba]
        self.remover_de_inventario(index_bomba)

        if caracter == "BM":
            caracter = "EXP"
        elif caracter == "BC":
            caracter = "SNW"

        xy = (yx[1], yx[0]) # xd
        bomba = Bomba(self.laberinto, caracter, xy, self.senal_corregir_lobo)
        bomba.explosion()

        self.bombas.append(bomba)

    def pausar(self):
        if not self.juego_pausado:
            self.temporizador_canones.pausar()
            self.temporizador_juego.pausar()
            self.temporizador_refrescar.stop()
   
            for e in self.entidades:
                if e.moviendose:
                    e.temporizador_moverse.stop()
            for b in self.bombas:
                if b.explotando:
                    b.temporizador.pausar()
            
        else: # Resumir
            self.temporizador_canones.reanudar()
            self.temporizador_juego.reanudar()
            self.temporizador_refrescar.start()
   
            for e in self.entidades:
                if e.moviendose:
                    e.temporizador_moverse.start()

            for b in self.bombas:
                if b.explotando:
                    b.temporizador.reanudar()

        self.juego_pausado = not self.juego_pausado


    def salir(self):
        print("Adios...")
        exit()

    DIRECCIONES = {'D': (1, 0), 'A': (-1, 0), 'W': (0, -1), 'S': (0, 1)}
    def procesar_tecla(self, tecla):
        
        if tecla in BackendJuego.DIRECCIONES.keys():
            self.conejo.iniciar_movimiento(BackendJuego.DIRECCIONES[tecla])
        elif tecla == "G":
            self.intentar_agarrar_bomba()
        elif tecla == "P":
            self.pausar()

        self.historial_teclas.append(tecla)

        self.revisar_cheats()

    