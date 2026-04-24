def usuario_permitido(nombre: str, usuarios_no_permitidos: list[str]) -> bool:
    # ¿Hay que además revisar que el nombre es válido?
    # Asumiré que no..?
    return nombre not in usuarios_no_permitidos


def serializar_mensaje(mensaje: str) -> bytearray:
    return bytearray(mensaje.encode(encoding="utf-8"))


# Hace zigzag gracias a step, i con (0, 1, 2) corresponde a si pertenece a (A, B, C)
def separar_mensaje(mensaje: bytearray) -> list[bytearray]:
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

def encriptar_mensaje(mensaje: bytearray) -> bytearray:
    A, B, C = separar_mensaje(mensaje)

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


def codificar_largo(largo):
    return bytearray(largo.to_bytes(4, 'big'))

def crear_bloques(mensaje):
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

def codificar_mensaje(mensaje: bytearray) -> list[bytearray]:
    inicio = codificar_largo(len(mensaje))

    bloques = crear_bloques(mensaje)

    mensaje_codificado = []
    mensaje_codificado.append(inicio)
    for i in range(len(bloques)):
        mensaje_codificado.append(codificar_largo(i+1))
        mensaje_codificado.append(bloques[i])

    return mensaje_codificado

# Para custom testing
if __name__ == "__main__":
    mensaje = bytearray(b"1"*100)

    for x in codificar_mensaje(mensaje):
        print(len(x))
        print(x)
    # print(codificar_mensaje(mensaje))
