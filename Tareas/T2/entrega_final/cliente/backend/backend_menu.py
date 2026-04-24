
from PyQt6.QtCore import QObject, pyqtSignal

# Backend del menu


class BackendMenu(QObject):
    senal_actualizar_puntajes = pyqtSignal(str)
    senal_informar_iniciar_juego = pyqtSignal(str)
    senal_iniciar_juego = pyqtSignal(str, int, float)

    senal_popup = pyqtSignal(str)

    # Interno
    senal_actualizar_puntajes_interno = pyqtSignal(str)
    senal_usuario_bloqueado = pyqtSignal(str)

    def __init__(self) -> None:
        print("Instancia de BackendMenu creado")
        super().__init__()

        self.senal_actualizar_puntajes_interno.connect(
            self.actualizar_puntajes)
        self.senal_usuario_bloqueado.connect(self.informar_usuario_bloqueado)

        self.info_personas = []
        # Asumo va aquí

    def conectar_networking(self, network):
        self.networking = network
        network.init_senales_menu(self.senal_actualizar_puntajes_interno,
                                  self.senal_informar_iniciar_juego,
                                  self.senal_usuario_bloqueado)

        # Request Hall of fame: Pide los datos para el salón de la fama
        self.networking.mandar_comando("REQ:HAL")

    def texto_puntajes(self):
        puntajes_personas = []

        for trupla in self.info_personas:
            usuario, nivel, puntaje = trupla

            tupla = (puntaje, usuario)
            puntajes_personas.append(tupla)

        puntajes_personas.sort(reverse=True)
    
        filtrado = ""
        i = 1
        for tupla in puntajes_personas:
            puntaje, usuario = tupla
            filtrado += f"{i}. {usuario}: {puntaje:.2f} puntos\n"
            i += 1

        return filtrado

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

    def terminar_ejecucion(self):  # Llamado desde Frontend
        print("Cerrando programa...")
        exit()

    def actualizar_puntajes(self, texto_hall):  # Llamado desde networking
        self.info_personas = []

        for line in texto_hall.split("\n"):
            usuario, nivel, puntaje = line.split(",")

            self.info_personas.append((usuario, int(nivel), float(puntaje)))

        filtrado = self.texto_puntajes()
        self.senal_actualizar_puntajes.emit(filtrado)

    def revisar_usuario(self, nombre_usuario):  # Llamado desde Frontend
        razones = self.razones_de_mal_nombre(nombre_usuario)

        if razones == []:
            # Solo se pregunta al servidor si el usuario esta bloqueado,
            #   si es que es un nombre de usuario válido
            self.networking.preguntar_nombre_valido(nombre_usuario)
            self.nombre_usuario = nombre_usuario
        else:
            mensaje = self.mensaje_desde_razones(razones)
            self.senal_popup.emit(mensaje)

    # Llamado desde networking
    def informar_usuario_bloqueado(self, nombre_usuario):
        self.senal_popup.emit(
            f"{nombre_usuario} es persona no grata.\n¡No podrá jugar!")

    def nivel_y_puntaje(self, nombre):
        nivel = 0
        puntaje = 0

        for trupla in self.info_personas:
            nombre, niv, pun = trupla

            if nombre == self.nombre_usuario:
                nivel = niv
                puntaje = pun

        return (nivel, puntaje)

    def iniciar_juego(self):  # Llamado por Frontend
        print("El usuario confirmó, ahora a iniciar el juego")
        nivel, puntaje = self.nivel_y_puntaje(self.nombre_usuario)

        self.senal_iniciar_juego.emit(self.nombre_usuario, nivel, puntaje)
