# Archivo que contiene a la clase temporizador con pausa
from PyQt6.QtCore import QTimer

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
        # print(f"> Pausado con {self.ms_restantes} ms restantes")

    def reanudar(self):
        if self.temporizador.isActive():
            return

        if not self.terminando_incompleto:
            self.temporizador.timeout.connect(self.terminar_incompleto)

        self.temporizador.start(self.ms_restantes)
        self.terminando_incompleto = True
        # print(f"> Reanudado con {self.ms_restantes} ms restantes")

    def terminar_incompleto(self):
        self.temporizador.start(self.duracion_ms)
        self.temporizador.timeout.disconnect(self.terminar_incompleto)

        self.terminando_incompleto = False
