# IO_UTIL.py es destinado a ser un archivo con métodos utiles
#  relacionados al manejo del input y output del usuario

# Inspirado por el trabajo de Anton Little (yo)
#  para Programación Avanzada 2023-1

INVALID = -1
LARGO_ESTANDAR = 60  # En caracteres


def print_enmarcado(texto, largo_absoluto=LARGO_ESTANDAR):
    lineas = texto.split("\n")

    max_len = max([len(linea) for linea in lineas])

    max_len = max(max_len, largo_absoluto-2)

    print("┌" + "─" * (max_len) + "┐")

    for linea in lineas:
        num_espacios = max_len - len(linea)

        espacios_izquierda = num_espacios // 2
        espacios_derecha = num_espacios - espacios_izquierda

        final = espacios_izquierda*" " + linea + espacios_derecha*" "

        print("│" + final + "│")

    print("└" + "─" * (max_len) + "┘")
    print()


def leer_str():
    return input("> ")

# Las opciones son un éntero del 1 al num_opciones


def leer_opcion(num_opciones):
    inp = input("> ")

    if inp == "-1":
        exit()

    if inp.isnumeric():
        value = int(inp)

        if value in range(1, num_opciones+1):
            return value

    print(
        f"Opción '{inp}' no valida, por favor escoja un entero entre 1 y {num_opciones}. O -1 para cerrar.")

    return leer_opcion(num_opciones)  # Recursión util :)


def esperar_confirmacion():
    input("Aprete enter para continuar > ")


def boolean_input():
    inp = input("Y/N > ")

    while inp not in "YN":
        inp = input(
            f"{inp} no responde la anterior pregunta, ingresé 'Y', 'N' o '-1' para cerrar > ")

        if inp == "-1":
            exit()

    return (inp == "Y")

# -------------------------------- TEXTS ---------------------------------


intro_text = """
DCCHEXXPLODING
Anton Little

IIC2233 
2023-2
"""

menu_acciones_text = """
Menu de Acciones

Elija una opción:

(1) Mostrar Tablero     
(2) Limpiar Tablero     
(3) Solucionar Tablero  
(4) Salir del Programa  
"""
