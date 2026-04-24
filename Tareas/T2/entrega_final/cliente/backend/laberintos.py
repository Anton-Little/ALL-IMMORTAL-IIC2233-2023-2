# Este archivo contiene la clase Laberinto y CargadorLaberintos
from parametros import ANCHO_LABERINTO, LARGO_LABERINTO
import os

# Guarda el laberinto y permite modificarlo,
#  solo se usa una instancia de esta clase en el juego a la vez


class Laberinto:
    def __init__(self, tablero):
        self.tablero = tablero

        self.alto = len(tablero)
        self.ancho = len(tablero[0])

    # Devuelve las posiciónes del caracter en el tablero
    def posiciones_de(self, caracter: str) -> list:
        posiciones = []

        for y in range(self.alto):
            for x in range(self.ancho):
                c = self.tablero[y][x]
                if c == caracter:
                    posiciones.append((x, y))

        return posiciones

    def contiene_posicion(self, xy: tuple) -> bool:
        x, y = xy

        valid_y = 0 <= y < self.alto
        valid_x = 0 <= x < self.ancho

        if valid_x and valid_y:
            return True

        return False

    def at(self, xy: tuple) -> str:
        return self.tablero[xy[1]][xy[0]]

    def set(self, caracter: str, xy: tuple):
        x, y = xy
        self.tablero[y][x] = caracter

    def copia_tablero(self) -> list:
        copia = []

        for y in range(len(self.tablero)):
            fila = []
            for x in range(len(self.tablero[0])):
                fila.append(self.tablero[y][x])

            copia.append(fila)

        return copia

    # Gracias Tarea 1
    def imprimir_tablero(self):
        self.tablero = tablero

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

    def tablero_lleno_de(c):
        return [[c]*ANCHO_LABERINTO]*LARGO_LABERINTO


# Clase que se encarga de cargar laberintos desde un archivo
class CargadorDeLaberintos:

    def __init__(self):
        pass

    def tablero_desde_lineas(self, splits):
        tablero = []

        for linea in splits:
            fila = linea.split(",")[:ANCHO_LABERINTO]
            tablero.append(fila)

        return tablero

    def cargar_laberinto(self, nombre):
        ruta = os.path.join("entrega_final", "assets", "laberintos", nombre)

        nuevo_tablero = []
        with open(ruta) as file:
            data = file.read()
            lineas = data.split("\n")[:ANCHO_LABERINTO]

            nuevo_tablero = self.tablero_desde_lineas(lineas)

        return nuevo_tablero
