from copy import copy
from collections import defaultdict
from functools import reduce
from itertools import product
from typing import Generator

from parametros import RUTA_PELICULAS, RUTA_GENEROS
from utilidades import (
    Pelicula, Genero, obtener_unicos, imprimir_peliculas,
    imprimir_generos, imprimir_peliculas_genero
)


# ----------------------------------------------------------------------------
# Parte 1: Cargar dataset
# ----------------------------------------------------------------------------

def cargar_peliculas(ruta: str) -> Generator:
    with open(ruta) as file:
            data = file.read()
            
            lineas = data.split("\n")
            csv_titles = lineas[0] 

            for linea in lineas[1:]:
                atributos = linea.split(",")

                atributos[0] = int(atributos[0])

                atributos[3] = int(atributos[3])
                atributos[4] = float(atributos[4])

                yield Pelicula(*atributos)


def cargar_generos(ruta: str) -> Generator:
    with open(ruta) as file:
        data = file.read()
        
        lineas = data.split("\n")
        csv_titles = lineas[0] 

        for linea in lineas[1:]:
            atributos = linea.split(",")

            atributos[1] = int(atributos[1])

            yield Genero(*atributos)


# ----------------------------------------------------------------------------
# Parte 2: Consultas sobre generadores
# ----------------------------------------------------------------------------

def obtener_directores(generador_peliculas: Generator) -> set:

    gen_mappeado = map(lambda x: x.director, generador_peliculas)

    set_directores = obtener_unicos(gen_mappeado)

    return set_directores

''' Igual buena idea uwu
def recursive_list(gen, list):

    next_item = next(gen, "end")

    if next_item == "end":
        return list

    list.append(next_item.director)

    return recursive_list(gen, list)
'''
    


def obtener_str_titulos(generador_peliculas: Generator) -> str:
    gen_mappeado = map(lambda x: x.titulo, generador_peliculas)

    string_pedido = ", ".join(gen_mappeado)

    return string_pedido

def comparar_rating(pelicula, rating_borde, comparacion):
    if rating_borde == None:
        return True

    R = float(pelicula.rating)

    if comparacion == ">=":
        return (R >= rating_borde)
    else:
        return (R <= rating_borde)

def filtrar_peliculas(
    generador_peliculas: Generator,
    director: str | None = None,
    rating_min: float | None = None,
    rating_max: float | None = None
) -> filter:
    
   return filter(lambda pelicula: ([pelicula.director == director, True][director == None] and comparar_rating(pelicula, rating_min, ">=") and comparar_rating(pelicula, rating_max, "<=")), generador_peliculas)


def filtrar_peliculas_por_genero(
    generador_peliculas: Generator,
    generador_generos: Generator,
    genero: str | None = None
) -> Generator:
    
    pares = product(generador_peliculas, generador_generos)

    return filter(lambda par: (par[0].id_pelicula == par[1].id_pelicula and [par[1].genero == genero, True][genero == None]), pares)


# ----------------------------------------------------------------------------
# Parte 3: Iterables
# ----------------------------------------------------------------------------

class DCCMax:
    def __init__(self, peliculas: list) -> None:
        self.peliculas = peliculas

    def __iter__(self):
        return IteradorDCCMax(self.peliculas)


class IteradorDCCMax:
    def __init__(self, iterable_peliculas: list) -> None:
        self.peliculas = copy(iterable_peliculas)

        # Espero así se supone se haga el ordenamiento
        sorted_peliculas = sorted(self.peliculas, key=lambda x: (x.estreno, -x.rating)) 
        self.peliculas = sorted_peliculas

    def __iter__(self):
        return self

    def __next__(self) -> tuple:
        if self.peliculas == []:
            # Se levanta la excepción correspondiente
            raise StopIteration()
        else:
            peli = self.peliculas.pop(0)
            return peli


if __name__ == '__main__':
    print('> Cargar películas:')
    imprimir_peliculas(cargar_peliculas(RUTA_PELICULAS))
    print()

    print('> Cargar géneros')
    imprimir_generos(cargar_generos(RUTA_GENEROS), 5)
    print()

    print('> Obtener directores:')
    generador_peliculas = cargar_peliculas(RUTA_PELICULAS)
    print(list(obtener_directores(generador_peliculas)))
    print()

    print('> Obtener string títulos')
    generador_peliculas = cargar_peliculas(RUTA_PELICULAS)
    print(obtener_str_titulos(generador_peliculas))
    print()

    print('> Filtrar películas (por director):')
    generador_peliculas = cargar_peliculas(RUTA_PELICULAS)
    imprimir_peliculas(filtrar_peliculas(
        generador_peliculas, director='Christopher Nolan'
    ))
    print('\n> Filtrar películas (rating min):')
    generador_peliculas = cargar_peliculas(RUTA_PELICULAS)
    imprimir_peliculas(filtrar_peliculas(generador_peliculas, rating_min=9.1))
    print('\n> Filtrar películas (rating max):')
    generador_peliculas = cargar_peliculas(RUTA_PELICULAS)
    imprimir_peliculas(filtrar_peliculas(generador_peliculas, rating_max=8.7))
    print()

    print('> Filtrar películas por género')
    generador_peliculas = cargar_peliculas(RUTA_PELICULAS)
    generador_generos = cargar_generos(RUTA_GENEROS)
    imprimir_peliculas_genero(filtrar_peliculas_por_genero(
        generador_peliculas, generador_generos, 'Biography'
    ))
    print()

    print('> DCC Max')
    for (estreno, pelis) in DCCMax(list(cargar_peliculas(RUTA_PELICULAS))):
        print(f'\n{estreno:^80}\n')
        imprimir_peliculas(pelis)
    
