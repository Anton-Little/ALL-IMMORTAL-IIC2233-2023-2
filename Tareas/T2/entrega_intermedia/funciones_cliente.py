def validacion_formato(nombre: str) -> bool:
    largo_bueno = len(nombre) >= 3 and len(nombre) <= 16
    es_alnum = nombre.isalnum()
    alguna_mayuscula = any([c.isupper() for c in nombre])
    algun_numero = any([c.isnumeric() for c in nombre])

    return largo_bueno and es_alnum and alguna_mayuscula and algun_numero

# Anton, Considera hacer una clase, hay muchos argumentos

# Suuuuuper util para no reutilizar código
def marcar_en_dirección(xy, paso, tablero, laberinto):
    x, y = xy
    while en_laberinto((x, y), tablero) and laberinto[y][x] != "P":
        tablero[y][x] = 1
        x += paso[0]
        y += paso[1]

BRUJULA = {"CU": (0, -1), "CL": (-1, 0), "CR": (1, 0), "CD": (0, 1)}

def marcar_cañon(xy, casilla, tablero, laberinto):
    paso = BRUJULA[casilla]

    marcar_en_dirección(xy, paso, tablero, laberinto)

def marcar_lobo(xy, casilla, tablero, laberinto):
    if casilla == "LH":
        marcar_en_dirección(xy, (-1, 0), tablero, laberinto)  # Izquierda
        marcar_en_dirección(xy, (1, 0), tablero, laberinto)  # Derecha

    if casilla == "LV":
        marcar_en_dirección(xy, (0, -1), tablero, laberinto)  # Arriba
        marcar_en_dirección(xy, (0, 1), tablero, laberinto)  # Abajo

def generar_tablero_marcado(laberinto):
    tablero_marcado = []
    for y in range(len(laberinto)):
        tablero_marcado.append([0]*len(laberinto[0]))

    # Ahora marcaremos las casillas

    for y in range(len(laberinto)):
        for x in range(len(laberinto[0])):
            casilla = laberinto[y][x]

            # Detección de malos
            if len(casilla) == 1:
                continue

            if casilla[0] == "C":
                marcar_cañon((x, y), casilla, tablero_marcado, laberinto)

            if casilla[0] == "L":
                marcar_lobo((x, y), casilla, tablero_marcado, laberinto)

    return tablero_marcado

def riesgo_mortal(laberinto: list[list]) -> bool:
    tablero_marcado = generar_tablero_marcado(laberinto)

    (cx, cy) = xy_conejo(laberinto)

    return (tablero_marcado[cy][cx] == 1)


def usar_item(item: str, inventario: list) -> tuple[bool, list]:
    if item in inventario:
        inventario.remove(item)
        return (True, inventario)

    return (False, inventario)


def calcular_puntaje(tiempo: int, vidas: int, cantidad_lobos: int, PUNTAJE_LOBO: int) -> float:
    if cantidad_lobos == 0:
        return (0.0)

    p = tiempo * vidas / (cantidad_lobos * PUNTAJE_LOBO)
    return round(p, 2)


def xy_conejo(laberinto):
    for y in range(len(laberinto)):
        if "C" in laberinto[y]:
            x = laberinto[y].index("C")

            return (x, y)

    return None

def en_laberinto(xy, laberinto):
    x, y = xy

    valid_y = 0 <= y < len(laberinto)
    valid_x = 0 <= x < len(laberinto[0])

    if valid_x and valid_y:
        return True

    return False


DIRECCIONES = {"W": (0, -1), "A": (-1, 0), "S": (0, 1), "D": (1, 0)}
def validar_direccion(laberinto: list[list], tecla: str) -> bool:
    cx, cy = xy_conejo(laberinto)

    paso = DIRECCIONES[tecla]
    nueva_pos = (cx + paso[0], cy + paso[1])

    if not en_laberinto(nueva_pos, laberinto):
        return False

    destino = laberinto[nueva_pos[1]][nueva_pos[0]]

    return (destino in ["-", "S"])


# Para testing propio

# Gracias Tarea 
def imprimir_tablero(tablero: list):
    filas = len(tablero)
    columnas = len(tablero[0])
    tablero = [[str(x) for x in y] for y in tablero]
    tablero_largo = [[len(x) for x in y] for y in tablero]
    max_largo = max([max(x) for x in tablero_largo]) + 2
    tablero_ajustado = [
        [f"{' '*(max_largo - len(x))}{x}" for x in y] for y in tablero]

    columnas_ = " " * max_largo
    for indice in range(columnas):
        indice = str(indice)
        columnas_ += f"{' '*(max_largo - len(indice))}{indice}"

    print(columnas_)
    for indice in range(filas):
        indice = str(indice)
        fila = f"{' '*(max_largo - len(indice))}{indice}"

        fila += " " + "".join(tablero_ajustado[int(indice)])
        print(fila)
    print()

if __name__ == "__main__":
    tablero = [
        ["P", "P", "P", "P", "P", "P", "P", "P",
            "P", "P", "P", "P", "P", "P", "E", "P"],
        ["P", "-", "-", "-", "-", "-", "-", "-",
            "P", "-", "P", "-", "P", "-", "-", "P"],
        ["P", "-", "P", "-", "-", "P", "-", "CD",
            "-", "-", "-", "-", "-", "P", "-", "P"],
        ["P", "-", "P", "P", "-", "-", "-", "-",
            "P", "-", "-", "P", "P", "-", "-", "P"],
        ["P", "P", "-", "-", "P", "P", "P", "-",
            "-", "P", "-", "-", "LH", "-", "-", "P"],
        ["P", "-", "LH", "-", "-", "-", "P", "C",
            "-", "-", "P", "-", "-", "P", "-", "P"],
        ["P", "-", "-", "P", "-", "-", "P", "-",
            "P", "-", "P", "P", "-", "-", "LV", "P"],
        ["P", "P", "P", "-", "-", "P", "-", "P",
            "-", "P", "-", "P", "P", "-", "-", "P"],
        ["P", "P", "P", "P", "-", "P", "-", "P",
            "-", "P", "P", "P", "-", "-", "-", "P"],
        ["P", "-", "P", "P", "P", "-", "-", "P",
            "P", "-", "-", "-", "-", "P", "P", "P"],
        ["P", "P", "-", "-", "P", "-", "-", "-",
            "-", "P", "-", "P", "P", "-", "P", "P"],
        ["P", "P", "-", "P", "P", "P", "-", "P",
            "P", "P", "-", "-", "-", "P", "-", "P"],
        ["P", "P", "-", "-", "P", "P", "P", "-",
            "P", "P", "P", "-", "P", "P", "-", "P"],
        ["P", "-", "CR", "-", "-", "P", "-", "-",
            "-", "P", "-", "-", "-", "P", "-", "P"],
        ["P", "P", "P", "P", "-", "P", "-", "-",
            "-", "-", "LV", "P", "-", "P", "P", "P"],
        ["P", "P", "P", "P", "P", "P", "P", "S",
            "P", "P", "P", "P", "P", "P", "P", "P"],
    ]

    imprimir_tablero(generar_tablero_marcado(tablero))
    print(riesgo_mortal(tablero))
