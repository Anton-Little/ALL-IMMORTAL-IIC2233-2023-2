from typing import List
from clases import Tortuga
import pickle


###################
#### ENCRIPTAR ####
###################
def serializar_tortuga(tortuga: Tortuga) -> bytearray:
    try:
        bytes = pickle.dumps(tortuga)
        return bytearray(bytes)
    except AttributeError as e:
        raise ValueError()


def verificar_rango(mensaje: bytearray, inicio: int, fin: int) -> None:
    valido_i = inicio > 0
    valido_f = fin < len(mensaje)
    valido_orden = inicio < fin

    valido = valido_i and valido_f and valido_orden

    if not valido:
        raise AttributeError()

    return None


def codificar_rango(inicio: int, fin: int) -> bytearray:
    
    bytes_inicio = inicio.to_bytes(3, 'big')
    bytes_final = fin.to_bytes(3, 'big')

    rango_codificado = bytearray(bytes_inicio + bytes_final)

    return rango_codificado
    


def codificar_largo(largo: int) -> bytearray:
    return bytearray(largo.to_bytes(3, 'big'))


def separar_msg(mensaje: bytearray, inicio: int, fin: int) -> List[bytearray]:
    m_extraido = mensaje[inicio:fin+1]
    if len(m_extraido) % 2 == 1:
        m_extraido = m_extraido[::-1]

    m_extraido = bytearray(m_extraido)

    m_con_mascara = bytearray()
    for i in range(len(mensaje)):
        to_add = mensaje[i]
        if inicio <= i <= fin: # legal?
            curr = i - inicio
            to_add = curr
        
        m_con_mascara.append(to_add)

    return [m_extraido, m_con_mascara]


def encriptar(mensaje: bytearray, inicio: int, fin: int) -> bytearray:
    # Se la damos listas
    verificar_rango(mensaje, inicio, fin)

    m_extraido, m_con_mascara = separar_msg(mensaje, inicio, fin)
    rango_codificado = codificar_rango(inicio, fin)
    return (
        codificar_largo(fin - inicio + 1)
        + m_extraido
        + m_con_mascara
        + rango_codificado
    )


######################
#### DESENCRIPTAR ####
######################
def deserializar_tortuga(mensaje_codificado: bytearray) -> Tortuga:
    try:
        tortuga = pickle.loads(mensaje_codificado)
        return tortuga
    except ValueError as e:
        raise AttributeError()


def decodificar_largo(mensaje: bytearray) -> int:
    return int(mensaje[:3].hex(), base=16) # It works works


def separar_msg_encriptado(mensaje: bytearray) -> List[bytearray]:
    largo = decodificar_largo(mensaje)
    
    m_extraido = mensaje[3:(3+largo)]
    if largo % 2 == 1:
        m_extraido = m_extraido[::-1]
    m_extraido = bytearray(m_extraido)

    m_con_mascara = bytearray(mensaje[3+largo:-6])

    rango_codificado = bytearray(mensaje[-6:])

    return [m_extraido, m_con_mascara, rango_codificado]


def decodificar_rango(rango_codificado: bytearray) -> List[int]:
    inicio = int(rango_codificado[:3].hex(), base=16)
    fin = int(rango_codificado[3:6].hex(), base=16)

    return [inicio, fin]


def desencriptar(mensaje: bytearray) -> bytearray:
    extraido, con_mascara, rango_codificado = separar_msg_encriptado(mensaje)

    inicio, fin = decodificar_rango(rango_codificado)

    solucion = bytearray()
    for i in range(len(con_mascara)):
        b = con_mascara[i]
        if inicio <= i <= fin:
            b = extraido[i-inicio]
        
        solucion.append(b)
    
    return solucion


if __name__ == "__main__":

    print("\n\t--------- PROGRAMA ----------")
    # Tortuga
    tama = Tortuga("Tama2")
    print("Nombre: ", tama.nombre)
    print("Edad: ", tama.edad)
    print(tama.celebrar_anivesario())
    print()

    # Encriptar
    original = serializar_tortuga(tama)
    print("Original: ", original)
    encriptado = encriptar(original, 6, 24)
    print("Encriptado: ", encriptado)
    print()

    # Desencriptar
    mensaje =  bytearray(b'\x00\x00\x13roT\x07\x8c\x94sesalc\x06\x8c\x00\x00\x00\x00\x00\x80\x04\x958\x00\x00\x00\x01\x02\x03\x04\x05\x06\x07\x08\t\n\x0b\x0c\r\x0e\x0f\x10\x11\x12tuga\x94\x93\x94)\x81\x94}\x94(\x8c\x06nombre\x94\x8c\x05Tama2\x94\x8c\x04edad\x94K\x01ub.\x00\x00\x06\x00\x00\x18')
    desencriptado = desencriptar(mensaje)
    tama = deserializar_tortuga(desencriptado)

    # Tortuga
    print("Tortuga: ", tama)
    print("Nombre: ", tama.nombre)
    print("Edad: ", tama.edad)
