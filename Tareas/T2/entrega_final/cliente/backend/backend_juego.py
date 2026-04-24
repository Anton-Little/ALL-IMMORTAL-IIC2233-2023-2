# Clase encargada de administrar la lógica del juego
from PyQt6.QtCore import QObject, pyqtSignal, QTimer

from parametros import ANCHO_LABERINTO, LARGO_LABERINTO, CANTIDAD_VIDAS, VELOCIDAD_LOBO, PUNTAJE_LOBO, PUNTAJE_INF, TIEMPO_ENTRE_DISPAROS, PONDERADORES_LABERINTO, DURACION_NIVEL_INICIAL, FPS

# Todo esto va a fallar xd
from backend.entidades import ConejoChico, Lobo, Zanahoria, Canon, Bomba
from backend.temporizador import TemporizadorConPausa
from backend.laberintos import Laberinto, CargadorDeLaberintos

# Esta clase es bien grande no le voy a mentir
# Pero esta a cargo de practicamente todo lo importante:P


class BackendJuego(QObject):
    senal_actualizar_inventario = pyqtSignal(list)
    senal_actualizar_estado_partida = pyqtSignal(int, str, int, float)
    senal_actualizar_laberinto = pyqtSignal(list, list)
    senal_mostrar_termino_juego = pyqtSignal(str)
    senal_juego_terminado_bien = pyqtSignal(str)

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

        self.vidas_memoria = None
        self.inventario_memoria = None

    def conectar_networking(self, network):  # Llamado por Main
        self.networking = network

    def iniciar(self, nombre_usuario, nivel_completado):  # Llamado por Main
        self.nombre_usuario = nombre_usuario
        if nivel_completado == 3:
            nivel_completado = 0

        self.ir_a_nivel(nivel_completado+1)

    def corregir_vidas_e_inventario(self):
        if self.vidas_memoria != None:
            self.conejo.vidas = self.vidas_memoria
        else:
            self.conejo.vidas = max(1, CANTIDAD_VIDAS - self.nivel + 1)

        if self.inventario_memoria != None:
            self.inventario = self.inventario_memoria[:]

    def crear_nuevo_nivel(self, nombre_nivel: str):
        self.inventario = []
        self.laberinto = Laberinto(
            self.cargador.cargar_laberinto(nombre_nivel))

        self.conejo = ConejoChico(self.laberinto)
        self.senal_colisione_con_conejo.connect(self.conejo.manejar_colision)
        self.conejo.init_senales(
            self.senal_terminar_juego, self.senal_conejo_en_S)

        self.crear_entidades()
        self.bombas = []
        self.lobos_matados = 0

        self.corregir_vidas_e_inventario()

    def nuevo_nivel_senales(self):
        self.senal_actualizar_laberinto.emit(
            self.laberinto.tablero, Laberinto.tablero_lleno_de(0))
        self.senal_actualizar_inventario.emit(self.inventario)

        self.temporizador_refrescar = QTimer()
        self.temporizador_refrescar.timeout.connect(self.emitir_actualizacion)
        self.temporizador_refrescar.start(1000//FPS)  # FPS!!!

        self.temporizador_juego = TemporizadorConPausa()
        self.temporizador_juego.conectar(lambda: self.conejo.manejar_colision("Z")) #self.temporizador_juego.conectar(self.senal_terminar_juego.emit)  # -----------------------------------------------------------------------------------------------------------------
        self.temporizador_juego.iniciar(int(self.duracion_nivel)*1000)

    def set_constantes_nivel(self):
        # Nivel 1
        duracion = DURACION_NIVEL_INICIAL
        velocidad_lobo = VELOCIDAD_LOBO

        for i in range(0, self.nivel):
            duracion *= PONDERADORES_LABERINTO[i]
            velocidad_lobo /= PONDERADORES_LABERINTO[i]

        self.duracion_nivel = duracion
        self.velocidad_lobo = velocidad_lobo

    NIVELES = {1: "tablero_1.txt", 2: "tablero_2.txt", 3: "tablero_3.txt"}

    def ir_a_nivel(self, nivel):
        self.nivel = nivel
        self.set_constantes_nivel()

        self.crear_nuevo_nivel(BackendJuego.NIVELES[nivel])

        self.nuevo_nivel_senales()

    def tablero_porcentajes(self):
        tablero = []

        for y in range(LARGO_LABERINTO):
            fila = []
            for x in range(ANCHO_LABERINTO):
                fila.append(0)
            tablero.append(fila)

        cx, cy = self.conejo.posicion
        tablero[cy][cx] = self.conejo.porcentaje()

        for lobo in self.lobos:
            x, y = lobo.posicion
            tablero[y][x] = lobo.porcentaje()

        return tablero

    def crear_entidades(self):
        Lobo.velocidad_lobo = self.velocidad_lobo

        self.lobos = []
        self.canones = []
        self.zanahorias = []

        for y in range(LARGO_LABERINTO):
            for x in range(ANCHO_LABERINTO):
                pos = (x, y)
                c = self.laberinto.at(pos)

                if c in ["LH", "LV"]:
                    lobito = Lobo(self.laberinto, pos)
                    lobito.init_senales(
                        self.senal_colisione_con_conejo, self.senal_lobo_murio)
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
        self.temporizador_canones.iniciar(TIEMPO_ENTRE_DISPAROS*1000)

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
        self.senal_actualizar_inventario.emit(
            self.inventario[:])  # Envía una copia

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

        # -----------------------------------------------------------------------------------------------------------------------------------------------------
        self.canones = list(map(lambda c: self.laberinto.set('-', c.posicion), self.canones))[0:0]

    def cheat_vidas_infinitas(self):
        print("> Cheat I-N-F activado <")
        self.conejo.immortal = True
        self.temporizador_juego.pausar() # Siuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuu
    def revisar_cheats(self):
        if len(self.historial_teclas) < 3:
            return

        ultimos_3 = "".join([str(c) for c in self.historial_teclas[-3:]])
        if ultimos_3 == "KIL":
            self.cheat_matar_todos()
        elif ultimos_3 == "INF":
            self.cheat_vidas_infinitas()

    # Sacado de entrega intermedia
    def calcular_puntaje(self, tiempo: int, vidas: int, cantidad_lobos: int, PUNTAJE_LOBO: int) -> float:
        if cantidad_lobos == 0:
            return (0.0)

        p = tiempo * vidas / (cantidad_lobos * PUNTAJE_LOBO)
        return round(p, 2)

    def calcular_puntaje_nivel(self):
        if self.conejo.immortal:
            return PUNTAJE_INF

        t = self.temporizador_juego.tiempo_restante_ms() // 1000
        v = self.conejo.vidas
        c = self.lobos_matados
        p = PUNTAJE_LOBO

        return self.calcular_puntaje(t, v, c, p)

    # ---------------------- Llamados por señales --------------------------

    def emitir_actualizacion(self):
        tiempo_restante = self.temporizador_juego.tiempo_restante_ms()//1000
        vidas_txt = str([self.conejo.vidas, "INFINITY!!!"]
                        [self.conejo.immortal])
        puntaje_falso = float(self.calcular_puntaje_nivel())

        self.senal_actualizar_estado_partida.emit(
            tiempo_restante, vidas_txt, self.lobos_matados, puntaje_falso)

        tablero = self.laberinto.copia_tablero()
        tablero_porcentajes = self.tablero_porcentajes()

        self.senal_actualizar_laberinto.emit(tablero, tablero_porcentajes)

    def nivel_completado(self):
        puntaje_nivel = self.calcular_puntaje_nivel()
        self.networking.nivel_completado(
            self.nombre_usuario, self.nivel, puntaje_nivel)

        self.vidas_memoria = self.conejo.vidas
        self.inventario_memoria = self.inventario[:]

        self.destruir_nivel()

        if self.nivel == 3:
            self.senal_juego_terminado_bien.emit(self.nombre_usuario)
            return

        self.ir_a_nivel(self.nivel+1)

    def terminar_juego(self):
        self.destruir_nivel()

        self.senal_mostrar_termino_juego.emit(self.nombre_usuario)

    def lobo_murio(self, lobo):  # Llamado por senal_lobo_murio
        self.lobos.remove(lobo)
        self.entidades.remove(lobo)

        self.lobos_matados += 1

    # Son las 2AM no se,
    #   por que estoy corrigiendo este bug en vez de hacer networking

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

        xy = (yx[1], yx[0])  # xd
        bomba = Bomba(self.laberinto, caracter, xy,
                      self.conejo, self.senal_corregir_lobo)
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

        else:  # Resumir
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
        print("Cerrando ventana juego...")
        exit()

    DIRECCIONES = {'D': (1, 0), 'A': (-1, 0), 'W': (0, -1), 'S': (0, 1)}

    def procesar_tecla(self, tecla):

        if tecla in BackendJuego.DIRECCIONES.keys() and not self.juego_pausado: # ---------------------------------- if tecla in BackendJuego.DIRECCIONES.keys():
            self.conejo.iniciar_movimiento(BackendJuego.DIRECCIONES[tecla])
        elif tecla == "G":
            self.intentar_agarrar_bomba()
        elif tecla == "P":
            self.pausar()

        self.historial_teclas.append(tecla)

        self.revisar_cheats()
