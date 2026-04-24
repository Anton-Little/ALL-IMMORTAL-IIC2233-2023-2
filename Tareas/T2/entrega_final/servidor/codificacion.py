''' codificacion.py
En este archivo se encuentran las clases:
Cryptografo, Codificador, Decodificador, Encriptador y Decriptador.
Este archivo fue testeado rigurosamente (ver if __name__ == "__main__")
para así asegurar que funcionará correctamente, en los usos de la aplicación.
La estrella del show es Cryptografo: busca ser importado por otras clases.
'''

# La palabra desencriptar no existe en la RAE,
#   así que yo la voy a llamar decriptar
# Clase encargada de decriptar bytearrays

import random


class Decriptador:

    def __init__(self):
        pass

    def decriptar(self, mensaje_encriptado: bytearray):
        ABC = self.ABC_desde_mensaje_encriptado(mensaje_encriptado)

        mensaje = self.juntar_mensaje(ABC, len(mensaje_encriptado)-1)

        return mensaje

    # Recorre ABC en zigzag
    def juntar_mensaje(self, ABC: bytearray, largo: int):
        i = 0
        step = 1

        mensaje = bytearray()
        for j in range(largo):
            mensaje.append(ABC[i][j//3])

            if (i == 0 and step == -1):
                step = 1
            elif (i == 2 and step == 1):
                step = -1
            else:
                i += step

        return mensaje

    def ABC_desde_mensaje_encriptado(self, mensaje_encriptado):
        n = mensaje_encriptado[0]

        ABC = []

        if n == ord("1"):
            ACB = mensaje_encriptado[1:]
            ABC = self.ABC_desde_ACB(ACB)
        elif n == ord("0"):
            BAC = mensaje_encriptado[1:]
            ABC = self.ABC_desde_BAC(BAC)

        return ABC

    def obtener_largos(self, XYZ):
        largo = len(XYZ)

        tercio = largo//3
        if largo % 3 == 0:
            return [tercio, tercio, tercio]

        orden_CBA = ((largo-1)//3) % 2
        # CBA:  0 1 0 1 0
        #   A:  v ^ v ^ v
        #   B:  v ^ v ^ v
        #   C:  v ^ v ^...

        len_A = tercio + (not orden_CBA)
        len_B = tercio + (largo-1) % 3
        len_C = tercio + orden_CBA

        return [len_A, len_B, len_C]

    def ABC_desde_ACB(self, ACB):

        len_A, len_B, len_C = self.obtener_largos(ACB)

        # Oh, no use len_B
        A = ACB[:len_A]
        C = ACB[len_A:len_A+len_C]
        B = ACB[len_A+len_C:]

        return [A, B, C]

    def ABC_desde_BAC(self, BAC):

        len_A, len_B, len_C = self.obtener_largos(BAC)

        # Oh, no use len_C
        B = BAC[:len_B]
        A = BAC[len_B:len_B+len_A]
        C = BAC[len_B+len_A:]

        return [A, B, C]


# Clase encargadada de encriptar bytearrays
class Encriptador:

    def __init__(self):
        pass

    # Hace zigzag gracias a step, i con (0, 1, 2)
    #      corresponde a si pertenece a (A, B, C)
    def separar_mensaje(self, mensaje: bytearray) -> list[bytearray]:
        ABC = [[], [], []]
        i = 0
        step = 1

        for byte in mensaje:
            ABC[i].append(byte)

            if (i == 0 and step == -1):
                step = 1
            elif (i == 2 and step == 1):
                step = -1
            else:
                i += step

        return [bytearray(ABC[0]), bytearray(ABC[1]), bytearray(ABC[2])]

    def encriptar(self, mensaje: bytearray) -> bytearray:
        A, B, C = self.separar_mensaje(mensaje)

        valor = A[0] + B[-1] + C[0]

        resultado = bytearray(b'1')
        if valor % 2 == 0:
            resultado.extend(A)
            resultado.extend(C)
            resultado.extend(B)
        else:
            resultado[0:1] = b'0'
            resultado.extend(B)
            resultado.extend(A)
            resultado.extend(C)

        return resultado

# Codifica bytearrays


class Codificador:
    def __init__(self):
        pass

    def codificar_largo(self, largo: int) -> bytearray:
        return bytearray(largo.to_bytes(4, 'big'))

    def crear_bloques(self, mensaje: bytearray) -> list:
        bloques = []

        bloque = []
        for i in range(len(mensaje)):
            bloque.append(mensaje[i])

            if (i+1) % 36 == 0:
                bloques.append(bytearray(bloque))
                bloque = []

        if bloque != []:
            while len(bloque) < 36:
                bloque.append(0)

            bloques.append(bytearray(bloque))

        return bloques

    def codificar_bytes(self, mensaje: bytearray) -> list[bytearray]:
        inicio = self.codificar_largo(len(mensaje))

        bloques = self.crear_bloques(mensaje)

        mensaje_codificado = []
        mensaje_codificado.append(inicio)
        for i in range(len(bloques)):
            mensaje_codificado.append(self.codificar_largo(i+1))
            mensaje_codificado.append(bloques[i])

        return mensaje_codificado

# Decodifica bytearrays, aunque es un solo método
#   la simetría y abstracción es bonita


class Decodificador:

    def __init__(self):
        pass

    def decodificar(self, bloques: list) -> bytearray:
        largo = int.from_bytes(bloques[0], byteorder='big')

        mensaje = bytearray()

        num_bloques = len(bloques)
        for i in range(1, num_bloques, 2):
            # Asumiremos que los bloques se envían en órden
            num_bloque = int.from_bytes(bloques[i], byteorder='big')

            informacion = bloques[i+1]

            mensaje.extend(informacion)

        mensaje = mensaje[:largo]

        return mensaje


# Codifica y Decodifica
# Esta clase es la creme de la creme del archivo,
# Su propósito es ser importada
class Cryptografo:

    def __init__(self):
        self.encriptador = Encriptador()
        self.decriptador = Decriptador()

        self.codificador = Codificador()
        self.decodificador = Decodificador()

    def encriptar_y_codificar_str(self, mensaje: str) -> list[bytearray]:
        encriptado = self.encriptador.encriptar(self.serializar(mensaje))

        codificado = self.codificador.codificar_bytes(encriptado)

        return codificado

    def decodificar_y_decriptar_str(self, bloques: list) -> str:
        bytes_encriptados = self.decodificador.decodificar(bloques)

        mensaje_bytes = self.decriptador.decriptar(bytes_encriptados)
        mensaje = self.deserializar(mensaje_bytes)

        return mensaje

    def juntar_bloques(self, bloques: list) -> bytearray:
        mensaje_largo = bytearray()
        for bloque in bloques:
            mensaje_largo.extend(bloque)
        return mensaje_largo

    def separar_bloques(self, bloques_juntos: bytearray) -> list:
        bloques = []
        b1 = bloques_juntos[:4]
        bloques.append(b1)

        bloques_juntos = bloques_juntos[4:]
        while True:
            b2 = bloques_juntos[:4]
            b3 = bloques_juntos[4:40]

            bloques.append(b2)
            bloques.append(b3)

            if len(bloques_juntos) > 40:
                bloques_juntos = bloques_juntos[40:]
            else:
                break

        return bloques

    def serializar(self, mensaje: str) -> bytearray:
        return bytearray(mensaje.encode(encoding="utf-8"))

    def deserializar(self, serializado: bytearray) -> str:
        return serializado.decode(encoding="utf-8")

# ------------------------------------- TESTING -----------------------------


ABC = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ _1234567890"


def generar_mensaje_random(largo):
    mensaje = "".join([ABC[random.randint(0, len(ABC)-1)]
                      for _ in range(largo)])
    return mensaje


def testear_mensaje_peligroso(mensaje_peligroso):
    print("Mensaje:     \t", mensaje_peligroso)
    c = Cryptografo()

    codificado = c.encriptar_y_codificar_str(mensaje_peligroso)
    print("Codificado:  \t", codificado)

    decodificado = c.decodificar_y_decriptar_str(codificado)
    print("Decodificado:\t", decodificado)


num_tests = 2048
if __name__ == "__main__":

    cryptografo = Cryptografo()

    print("Corriendo tests de codificación")

    for i in range(num_tests):
        mensaje = generar_mensaje_random(random.randint(3, 722))

        codificado = cryptografo.encriptar_y_codificar_str(mensaje)

        juntito = cryptografo.juntar_bloques(codificado)
        separado = cryptografo.separar_bloques(juntito)

        if separado != codificado:
            print("oh, oh")
            print("codificado: ", codificado)
            print("juntito:    ", juntito)
            print("separado:   ", separado)
            exit()

        decodificado = cryptografo.decodificar_y_decriptar_str(separado)

        if decodificado != mensaje:
            print("oh, oh")
            print("Mensaje:     \t", mensaje)
            print("Codificado:  \t", codificado)
            print("Decodificado:\t", decodificado)
            exit()

    print(f"Pasaron {num_tests} casos de prueba")
