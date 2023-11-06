import socket
#from constantes import SIZE_BUFFER
from PyQt6.QtCore import QObject, QThread, pyqtSignal

SIZE_BUFFER = 4096

# Primero, definiremos un QThread personalizado, que recibirá un socket
# Y se dedicará a escuchar cualquier mensaje de este y enviarlo al componente
class EscucharThread(QThread):
    # Señal que enviará información del mensaje al componente lógico
    senal_mensaje_del_servidor = pyqtSignal(str)
    senal2 = pyqtSignal()
    senal3 = pyqtSignal()

    def __init__(self, socket):
        super().__init__()
        self.socket = socket

    def run(self):
        print("Levantando el thread que escucha al servidor...")
        while True:
            data = self.socket.recv(SIZE_BUFFER).decode('utf-8')

            # Emitimos la señal con el mensaje decodificado
            self.senal_mensaje_del_servidor.emit(data)

# Clase encargada de todo el tejemaneje de Networking
#  Es decir, se preocupa de comunicarse con el Servidor
class BackendNetworking(QObject):
    def __init__(self, host: str, port: int) -> None:
        super().__init__()
        self.thread = None

        self.socket_cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.host = host
        self.port = port

        try:
            self.conectar_a_servidor()
            self.escuchar()
        except ConnectionError:
            print("Conexión terminada.")
            self.socket_cliente.close()
            exit()
    
    def conectar_a_servidor(self):
        self.socket_cliente.connect((self.host, self.port))
        print("Cliente conectado exitosamente al servidor.")

    def escuchar(self):
        # Revisamos si hay un thread que escucha activo o no,
        # y creamos uno en caso contrario
        if self.thread is None or not self.thread.isRunning():
            self.thread = EscucharThread(self.socket_cliente)

            # Conectamos la señal a una función que procese mensajes
            self.thread.senal_mensaje_del_servidor.connect(self.procesar_mensaje)

            # Empezamos el thread
            self.thread.start()

    # Aquí procesamos el contenido del mensaje
    def procesar_mensaje(self, mensaje):
        print(f"> {mensaje}")

    def mandar_comando(self, comando: str) -> None:
        self.socket_cliente.send(comando.encode("utf-8"))


# En este componente lógico instanciamos el socket para
# la comunicación, y las funciones de recepción y envío de mensajes.
# Esta hará uso de nuestro QThread para escuchar mensajes.
class BackendMenu(QObject):
    senal_informar_iniciar_juego = pyqtSignal(str)
    senal_iniciar_juego = pyqtSignal()

    senal_popup = pyqtSignal(str)

    def __init__(self, host: str, port: int) -> None:
        print("Instancia de BackendMenu creado")
        super().__init__()

        if host == -1 and port == -1:
            return
        self.networking = BackendNetworking(host, port)

    def terminar_ejecucion(self):
        print("Cerrando programa...")
        exit()

    # Editado
    # Devuelve una lista con las razones de por que el nombre es malo,
    #  de no haber ninguna, retorna una lista vacia.
    def razones_de_mal_nombre(self, nombre: str) -> bool:
        largo_bueno = len(nombre) >= 3 and len(nombre) <= 16
        es_alnum = nombre.isalnum()
        alguna_mayuscula = any([c.isupper() for c in nombre])
        algun_numero = any([c.isnumeric() for c in nombre])

        mensaje = []
        if not largo_bueno:
            mensaje.append("El largo del mensaje no esta entre 3 y 16")
        
        if not es_alnum:
            mensaje.append("El mensaje no es alfanumérico")
        
        if not alguna_mayuscula:
            mensaje.append("El mensaje no contiene mayusculas")
        
        if not algun_numero:
            mensaje.append("El mensaje no contiene un número")

        return mensaje

    def mensaje_desde_razones(self, razones):
        mensaje = "¡Oh no, el nombre es no-bueno!\nRazones:\n"

        mensaje += "\n".join(razones)

        return mensaje

    def revisar_usuario(self, nombre_usuario):
        razones = self.razones_de_mal_nombre(nombre_usuario)

        if razones == []:
            self.senal_informar_iniciar_juego.emit(nombre_usuario)
        else:
            mensaje = self.mensaje_desde_razones(razones)
            self.senal_popup.emit(mensaje)

    def iniciar_juego(self): # Llamado por FE
        print("El usuario confirmó, ahora a iniciar el juego")
        self.senal_iniciar_juego.emit()


from PyQt6.QtCore import QTimer
if __name__ == "__main__":
    print("Hello world")

    back = BackendMenu("172.25.208.1", 8000)

    comando = input("Envíe un comando al servidor > ")
    back.mandar_comando(comando)

    comando = input("Otro >")
    back.mandar_comando(comando)
    
    input("Press Enter to finish...")

    