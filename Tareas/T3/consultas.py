
import collections
import datetime
from functools import reduce
import itertools
import math
import utilidades
from math import ceil

from typing import Generator

# uwu
from utilidades import Peliculas, Funciones, Reservas


# Muy util:
def generador_vacio():
    return (vacio for vacio in [])


def peliculas_genero(generador_peliculas: Generator, genero: str) -> Generator:
    filtrado = filter(lambda p: p.genero == genero, generador_peliculas)

    return (p for p in filtrado)

def personas_mayores(generador_personas: Generator, edad: int) -> Generator:
    filtrado = filter(lambda p: p.edad >= edad, generador_personas)

    return (p for p in filtrado)

def DD_MM_AA(DD_MM_AAAA: str) -> str:
    DD_MM_ = DD_MM_AAAA[:6]
    AA = DD_MM_AAAA[8:10]

    return DD_MM_ + AA

def funciones_fecha(generador_funciones: Generator, fecha: str) -> Generator:
    fecha_a_buscar = DD_MM_AA(fecha)

    filtrado = filter(lambda f: f.fecha == fecha_a_buscar, generador_funciones)

    return (f for f in filtrado)

def ganador_pelicula(a: Peliculas, b: Peliculas) -> Peliculas:
    if len(a.titulo) > len(b.titulo):
        return a 
    if len(b.titulo) > len(a.titulo):
        return b
    
    # Titulos de igual largo:
    if a.rating > b.rating:
        return a
    if b.rating > a.rating:
        return b
    
    # Largo titulos y rating igual:
    return b

def titulo_mas_largo(generador_peliculas: Generator) -> str:
    reduced = reduce(ganador_pelicula, generador_peliculas)
    
    return reduced.titulo

# Devuelve AAAA-MM-DD
def normalizar_fecha(DD_MM_AA) -> str:
    # Me da miedo usar split("-") imaginate me saco un 1.0
    DD = DD_MM_AA[:2]
    MM = DD_MM_AA[3:5]
    AA = DD_MM_AA[6:8]
    
    AAAA = "20" + AA
    if int(AA) >= 24:
        AAAA = "19" + AA

    return f"{AAAA}-{MM}-{DD}"



def normalizar_fecha_funcion(f: Funciones) -> str:
    return Funciones(f.id, f.numero_sala, f.id_pelicula, f.horario, normalizar_fecha(f.fecha))

def normalizar_fechas(generador_funciones: Generator) -> Generator:
    mapeado = map(normalizar_fecha_funcion, generador_funciones)

    return (f for f in mapeado)
    

def personas_reservas(generador_reservas: Generator) -> set:
    return {r.id_persona for r in generador_reservas} 


def peliculas_en_base_al_rating(generador_peliculas: Generator, genero: str, rating_min: int, rating_max: int) -> Generator:
    filtrado = filter(lambda p: (p.genero == genero) and (rating_min <= p.rating <= rating_max), generador_peliculas)
    
    return (p for p in filtrado)


def mejor_pelicula(a: Peliculas, b: Peliculas):
    if a.rating > b.rating:
        return a
    if b.rating > a.rating:
        return b
    
    # ratings iguales

    if a.id < b.id:
        return a
    
    return b

def mejores_peliculas(generador_peliculas: Generator):
    print("¡IMPLEMENTAMÉ FLACO!")
    pass

def pelicula_mayor_rating(a: Peliculas, b: Peliculas) -> Peliculas:
    if a.rating > b.rating:
        return a
    if b.rating > a.rating:
        return b
    
    # Mismo rating
    return a

# Gracias a: 
# https://stackoverflow.com/questions/661603/how-do-i-know-if-a-generator-is-empty-from-the-start
def pelicula_genero_mayor_rating(generador_peliculas: Generator, genero: str) -> str:
    # Asumo puedo llamar del mismo archivo, o sea para algo creé las funciones
    peliculas_del_genero = peliculas_genero(generador_peliculas, genero)
    
    primera = next(peliculas_del_genero, -1)

    if primera == -1:
        return ""

    reducido = reduce(pelicula_mayor_rating, peliculas_del_genero, primera)

    return reducido.titulo

# ------------------------------------------- 2 generadores -----------------------------

def fechas_funciones_pelicula(generador_peliculas: Generator, generador_funciones: Generator, titulo: str):
    pelicula_filtrada = next(filter(lambda p: p.titulo == titulo, generador_peliculas), -1)

    if pelicula_filtrada == -1:
        return generador_vacio()

    id_pelicula = pelicula_filtrada.id

    funciones = filter(lambda f: f.id_pelicula == id_pelicula, generador_funciones)

    return (f.fecha for f in funciones)

def genero_mas_transmitido(generador_peliculas: Generator, generador_funciones: Generator, fecha: str) -> str:
    fecha = DD_MM_AA(fecha)

    funciones_en_fecha = filter(lambda f: f.fecha == fecha, generador_funciones)

    print("IMPLEMENTAME")
    pass

def id_funciones_genero(generador_peliculas: Generator, generador_funciones: Generator, genero: str):
    peliculas_de_genero = peliculas_genero(generador_peliculas, genero)

    ids_pelicula = {p.id for p in peliculas_de_genero}

    filtrado = filter(lambda f: f.id_pelicula in ids_pelicula, generador_funciones)
    return (f.id for f in filtrado)

def butacas_por_funcion(generador_reservas: Generator, generador_funciones: Generator, id_funcion: int) -> int:
    # Lol, no use generador_funciones
    resultado = reduce(lambda acumulado, reserva: acumulado + int(reserva.id_funcion == id_funcion), generador_reservas, 0)

    return resultado

def funciones_presentando_titulo(peliculas: Generator, funciones: Generator, titulo: str) -> Generator:
    pelicula = next(filter(lambda p: p.titulo == titulo, peliculas), -1)

    if pelicula == -1:
        return generador_vacio()

    funciones = filter(lambda f: f.id_pelicula == pelicula.id, funciones)

    return (f for f in funciones)

def salas_de_pelicula(generador_peliculas: Generator, generador_funciones: Generator, nombre_pelicula: str):
    funciones = funciones_presentando_titulo(generador_peliculas, generador_funciones, nombre_pelicula)
    
    return (f.numero_sala for f in funciones)

# ------------------------------ 3+ generadores -----------------------------

def personas_que_vieron_funciones(personas: Generator, reservas: Generator, funciones: Generator) -> Generator:
    id_funciones = {f.id for f in funciones}

    reservas_filtradas = filter(lambda r: r.id_funcion in id_funciones, reservas)
    id_personas = {r.id_persona for r in reservas_filtradas}

    # Asumo que nadie va a pedir 2 reservas al mismo tiempo
    personas_filtradas = filter(lambda p: p.id in id_personas, personas)

    return (p for p in personas_filtradas)


# Bien curioso el nombre de la función
# Jsjjsjs que enredo
def nombres_butacas_altas(generador_personas: Generator, generador_peliculas: Generator, generador_reservas: Generator,
                          generador_funciones: Generator, titulo: str, horario: int):

    funciones = funciones_presentando_titulo(generador_peliculas, generador_funciones, titulo)

    funciones_en_horario = filter(lambda f: f.horario == horario, funciones)

    personas = personas_que_vieron_funciones(generador_personas, generador_reservas, funciones_en_horario)

    return (p.nombre for p in personas)


def nombres_persona_genero_mayores(generador_personas: Generator, generador_peliculas: Generator,
                                   generador_reservas: Generator, generador_funciones: Generator, nombre_pelicula: str,
                                   genero: str, edad: int):
    funciones = funciones_presentando_titulo(generador_peliculas, generador_funciones, nombre_pelicula)

    personas = personas_que_vieron_funciones(generador_personas, generador_reservas, funciones)

    personas_filtradas = filter(lambda p: p.genero == genero and p.edad >= edad, personas)

    # Falta lo del set vacio
    return (p.nombre for p in personas_filtradas)

def genero_comun(generador_personas: Generator, generador_peliculas: Generator, generador_reservas: Generator,
                 generador_funciones: Generator, id_funcion: int) -> str:
    # xd only 3 genders según enunciado
    pass

def edad_promedio(generador_personas: Generator, generador_peliculas: Generator, generador_reservas: Generator,
                  generador_funciones: Generator, id_funcion: int) -> str:
    
    # Asumo con todas las asumiciones que estos siempre van a existir
    funcion = next(filter(lambda f: f.id == id_funcion, generador_funciones))
    pelicula = next(filter(lambda p: p.id == funcion.id_pelicula, generador_peliculas))

    personas = personas_que_vieron_funciones(generador_personas, generador_reservas, [funcion])

    suma_y_cantidad = reduce(lambda SyC, p: (SyC[0]+p.edad, SyC[1]+1), personas, (0, 0))

    promedio = int(ceil(suma_y_cantidad[0]/suma_y_cantidad[1]))

    respuesta_final = f"En la función {id_funcion} de la película {pelicula.titulo} la edad promedio del público es {promedio}."
    
    return respuesta_final

def obtener_horarios_disponibles(generador_peliculas: Generator, generador_reservas: Generator,
                                 generador_funciones: Generator, fecha_funcion: str, reservas_maximas: int):
    
    funciones_fecha = filter(lambda f: f.fecha == fecha_funcion, generador_funciones)

    print("Implementame!!!")
    pass

def personas_no_asisten(generador_personas: Generator, generador_reservas: Generator,
                        generador_funciones: Generator, fecha_inicio: str, fecha_termino: str):
    
    # Formato AAAA-MM-DD
    funciones_fecha_normalizada = normalizar_fechas(generador_funciones)

    # Usaremos el hecho que python permite comparar string lexicograficamente
    # "2023-09-11" > "2023-09-05": True
    # "1925-11-12" < "1966-04-30": True
    # "1999-11-10" > "1999-12-12": True
    # "2001-01-01" < "1960-01-01": False

    fecha_inicio = normalizar_fecha(DD_MM_AA(fecha_inicio))
    fecha_termino = normalizar_fecha(DD_MM_AA(fecha_termino))
    # Es la línea de código más trucha que he hecho todo el curso
    funciones_dentro = filter(lambda f: (fecha_inicio <= f.fecha <= fecha_termino), funciones_fecha_normalizada)

    set_personas = {p for p in generador_personas} # El set no se consume al ser usado
    personas_que_asistieron = personas_que_vieron_funciones(set_personas, generador_reservas, funciones_dentro)

    set_asistieron = {p for p in personas_que_asistieron}

    personas_que_no_asistieron = set_personas.difference(set_asistieron)

    return (p for p in personas_que_no_asistieron)


