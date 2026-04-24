import socket
from PyQt6.QtCore import QObject, QThread, pyqtSignal
from codificacion import Cryptografo

# No voy a hacer un archivo aparte para 2 constantes lol
VERBOSE = False
SIZE_BUFFER = 4096

# ¡Gracias contenidos por el código!

# Primero, definiremos un QThread personalizado, que recibirá un socket
# Y se dedicará a escuchar cualquier mensaje de este y enviarlo al componente


class EscucharThread(QThread):
    # Señal que enviará información del mensaje al componente lógico
    senal_mensaje_servidor = pyqtSignal(bytearray)
    senal_kaput = pyqtSignal()

    def __init__(self, socket):
        super().__init__()
        self.socket = socket

    def run(self):
        if VERBOSE:
            print("Levantando el thread que escucha al servidor...")
        while True:
            try:
                data = self.socket.recv(SIZE_BUFFER)

                # Emitimos la señal con el mensaje como bytearray
                self.senal_mensaje_servidor.emit(bytearray(data))
            except ConnectionError:
                self.senal_kaput.emit()
                break # --------------------------------------------------------------------------------------------------------------------------------------------------------------------
# Clase encargada de todo el tejemaneje de Networking,
#  Es decir, se preocupa de comunicarse con el Servidor
#  Sí, para el menu y el juego es el mismo BackendNetworking


class BackendNetworking(QObject):
    senal_servidor_kabum = pyqtSignal()

    def __init__(self, host: str, port: int) -> None:
        super().__init__()
        self.thread = None

        self.host = host
        self.port = port
        self.socket_cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        self.criptografo = Cryptografo()

        try:
            self.conectar_a_servidor()
            self.escuchar()
        except ConnectionError:
            print("Conexión terminada.")
            self.senal_servidor_kabum.emit()
            self.socket_cliente.close()

    def init_senales_menu(self, senal_actualizar_puntajes_,
                          senal_informar_iniciar_juego,
                          senal_usuario_bloqueado):
        self.senal_actualizar_puntajes_ = senal_actualizar_puntajes_
        self.senal_informar_iniciar_juego = senal_informar_iniciar_juego
        self.senal_usuario_bloqueado = senal_usuario_bloqueado

    def conectar_a_servidor(self):
        print("Intentando conectarse al servidor...")
        self.socket_cliente.connect((self.host, self.port))
        print("Cliente conectado exitosamente al servidor.")

    def escuchar(self):
        # Revisamos si hay un thread que escucha activo o no,
        # y creamos uno en caso contrario
        if self.thread is None or not self.thread.isRunning():
            self.thread = EscucharThread(self.socket_cliente)
            self.thread.senal_kaput.connect(self.senal_servidor_kabum.emit)

            # Conectamos la señal a una función que procese mensajes
            self.thread.senal_mensaje_servidor.connect(self.procesar_mensaje)

            # Empezamos el thread
            self.thread.start()

    # Aquí procesamos el contenido del mensaje
    def procesar_mensaje(self, codificado: bytearray):
        if VERBOSE:
            print("codificado recibido: ", codificado)

        bloques = self.criptografo.separar_bloques(codificado)
        mensaje = self.criptografo.decodificar_y_decriptar_str(bloques)

        if VERBOSE:
            print("Mensaje recibido: ", mensaje)

        identificador, info = mensaje.split(":")

        if identificador == "HAL":
            self.senal_actualizar_puntajes_.emit(info)
        elif identificador == "VAL":
            self.manejar_respuesta_VAL(info)

    # ----------------------------- MENU ------------------------------------

    def manejar_respuesta_VAL(self, info: str):
        respuesta, usuario = info.split(",")
        if respuesta == "N":
            self.senal_usuario_bloqueado.emit(usuario)
        elif respuesta == "Y":
            self.senal_informar_iniciar_juego.emit(usuario)

    def preguntar_nombre_valido(self, nombre_usuario: str):
        self.mandar_comando(f"VAL:{nombre_usuario}")

    def mandar_comando(self, comando: str) -> None:
        bloques = self.criptografo.encriptar_y_codificar_str(comando)
        bloques_juntos = self.criptografo.juntar_bloques(bloques)

        if VERBOSE:
            print(f"Enviando: {bloques_juntos}")

        self.socket_cliente.send(bloques_juntos)

    # ---------------------------- JUEGO --------------------------

    def nivel_completado(self, nombre: str, nivel: int, puntaje: float):
        mensaje = f"STR:{nombre},{nivel},{puntaje:.2f}"

        self.mandar_comando(mensaje)
