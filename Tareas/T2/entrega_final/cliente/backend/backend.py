import socket
#from constantes import SIZE_BUFFER
from PyQt6.QtCore import QObject, QThread, pyqtSignal

'''
# Primero, definiremos un QThread personalizado, que recibirá un socket
# Y se dedicará a escuchar cualquier mensaje de este y enviarlo al componente
class EscucharThread(QThread):
    # Señal que enviará información del mensaje al componente lógico
    senal_mensaje_del_servidor = pyqtSignal(str)

    def __init__(self, socket):
        super().__init__()
        self.socket = socket

    def run(self):
        print("Levantando el thread que escucha al servidor...")
        while True:
            data = self.socket.recv(SIZE_BUFFER).decode('utf-8')

            # Emitimos la señal con el mensaje decodificado
            self.senal_mensaje_del_servidor.emit(data)
'''



# En este componente lógico instanciamos el socket para
# la comunicación, y las funciones de recepción y envío de mensajes.
# Esta hará uso de nuestro QThread para escuchar mensajes.
class Logica(QObject):
    senal_popup = pyqtSignal(str)

    def __init__(self, host: str, port: int) -> None:
        super().__init__()
        self.thread = None

        '''print("Inicializando cliente...")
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

        '''

    '''
    def conectar_a_servidor(self):
        self.socket_cliente.connect((self.host, self.port))
        print("Cliente conectado exitosamente al servidor.")

    def escuchar(self):
        # Revisamos si hay un thread que escucha activo o no,
        # y creamos uno en caso contrario
        if self.thread is None or not self.thread.isRunning():
            self.thread = EscucharThread(self.socket_cliente)
            # Conectamos la señal a una función que procese mensajes
            self.thread.senal_mensaje_del_servidor.connect(
                self.procesar_mensaje)
            # Empezamos el thread
            self.thread.start()

    # Aquí procesamos el contenido del mensaje
    # Para este ejemplo, solo lo mandamos al frontend
    def procesar_mensaje(self, mensaje):
        self.senal_update_label.emit(mensaje)

    def mandar_comando(self, comando: str) -> None:
        self.socket_cliente.send(comando.encode("utf-8"))
    '''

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
            print("Good name!")
        else:
            mensaje = self.mensaje_desde_razones(razones)
            self.senal_popup.emit(mensaje)

             



                

