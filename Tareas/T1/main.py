import sys

from tablero import Tablero

from imprimir_tablero import imprimir_tablero
from textos import *
from IO_UTIL import *

def verificar_nombre(username):
    buen_largo = (len(username) >= 4)

    buen_syntax = username.isalpha()

    return buen_largo and buen_syntax

def cargar_tablero(nombre_tablero):
    tablero_cargado = Tablero([["--"]])

    existe = tablero_cargado.reemplazar(nombre_tablero)

    if existe:
        return tablero_cargado

    return False

if __name__ == "__main__":
    # Intente hacer "py main.py hola mundo"
    argumentos_por_consola = sys.argv

    if len(argumentos_por_consola) < 3:
        print("Debe entregar 2 argumentos por consola para poder ejecutar el programa")
        print("Cerrando...")
        exit()

    nombre_usuario = argumentos_por_consola[1]
    nombre_tablero = argumentos_por_consola[2]

    buen_nombre = verificar_nombre(nombre_usuario)

    tablero_cargado = cargar_tablero(nombre_tablero)

    terminar = (not buen_nombre) or (not tablero_cargado)
    if not buen_nombre:
        print("Mal nombre")

    if not tablero_cargado:
        print("Mal tablero")

    if terminar:
        print("Adios")
        exit()

    tablero = tablero_cargado

    while True:
        print_enmarcado(menu_acciones_text)

        opcion = leer_opcion(4)

        if opcion == 1:
            print("Tablero: ")
            imprimir_tablero(tablero.tablero)

        elif opcion == 2:
            tablero.limpiar()
            print("Tablero limpiado con éxito.")

        elif opcion == 3:
            solucion = tablero.solucionar()

            if solucion == []:
                print("No se encontro solución ;(")
                esperar_confirmacion()
                continue # Próxima iteración del while True
            
            print("¡Se ha encontrado una solución!")
            print("Solución:")
            imprimir_tablero(solucion)

            print("¿Desea reemplazar el tablero por su solución?")
            reemplazar = boolean_input()

            if reemplazar:
                tablero.tablero = solucion

                print("Tablero ha sido reemplazado")

        elif opcion == 4:
            exit()

        esperar_confirmacion()
    

    

    



