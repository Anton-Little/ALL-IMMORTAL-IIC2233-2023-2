import collections
from functools import reduce
from math import ceil

from typing import Generator

from utilidades import Peliculas, Funciones, Reservas, Personas


def generador_vacio():
    # Lolazo
    return (vacio for vacio in "")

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

def personas_reservas(generador_reservas: Generator):
    return {r.id_persona for r in generador_reservas}

def peliculas_en_base_al_rating(generador_peliculas: Generator, genero: str, rating_min: int, rating_max: int) -> Generator:
    filtrado = filter(lambda p: (p.genero == genero) and (
        rating_min <= p.rating <= rating_max), generador_peliculas)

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

# De no poder usar sort() se me ocurre usar un reduce recursivo para sortearla,
# ala bubble sort, onda los más grandes a la izquierda y los más chicos a la derecha
def mejores_peliculas(generador_peliculas: Generator):
    # Asumiremos que esto es legal: https://github.com/IIC2233/Syllabus/issues/406
    peliculas = [p for p in generador_peliculas]

    # Nada de sideeffects, lea la documentación de list.sort()
    # Esta es STABLE, el órden se mantiene en case de empate, así que esto es 100% válido
    peliculas.sort(key=lambda p: p.id)
    peliculas.sort(key=lambda p: p.rating, reverse=True)

    return peliculas[:20]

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

# ------------------------------------------- 2 generadores ----------------------------

def fechas_funciones_pelicula(generador_peliculas: Generator, generador_funciones: Generator, titulo: str):
    pelicula_filtrada = next(
        filter(lambda p: p.titulo == titulo, generador_peliculas), -1)

    if pelicula_filtrada == -1:
        return generador_vacio()

    id_pelicula = pelicula_filtrada.id

    funciones = filter(lambda f: f.id_pelicula ==
                       id_pelicula, generador_funciones)

    return (f.fecha for f in funciones)

def paso_diccionario_generos(diccionario, p: Personas):

    if p.genero not in diccionario:
        diccionario[p.genero] = 0

    diccionario[p.genero] += 1

    return diccionario

def genero_mas_transmitido(generador_peliculas: Generator, generador_funciones: Generator, fecha: str) -> str:
    fecha = DD_MM_AA(fecha)

    funciones_en_fecha = filter(
        lambda f: f.fecha == fecha, generador_funciones)
    id_peliculas = {f.id_pelicula for f in funciones_en_fecha}

    if len(id_peliculas) == 0:
        return ""

    peliculas = filter(lambda p: p.id in id_peliculas, generador_peliculas)

    # XD No lo puedo creer, la reutilización es increíble
    generos = generos_desde_generador(peliculas)

    return generos[0]

def id_funciones_genero(generador_peliculas: Generator, generador_funciones: Generator, genero: str):
    peliculas_de_genero = peliculas_genero(generador_peliculas, genero)

    ids_pelicula = {p.id for p in peliculas_de_genero}

    filtrado = filter(lambda f: f.id_pelicula in ids_pelicula,
                      generador_funciones)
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
    funciones = funciones_presentando_titulo(
        generador_peliculas, generador_funciones, nombre_pelicula)

    return (f.numero_sala for f in funciones)

# ------------------------------ 3+ generadores -----------------------------

# Me encantó tener que hacer otro método para satisfacer la necesidad de no poder hacer [funcion]
# Siento que estas habilidades serán muy utiles cuando me desarrolle como programador profesional
def personas_que_vieron_funcion(personas: Generator, reservas: Generator, funcion: Funciones) -> Generator:
    reservas_filtradas = filter(lambda r: r.id_funcion == funcion.id, reservas)

    # Wow, que bacán copiar código me encanta...
    id_personas = {r.id_persona for r in reservas_filtradas}

    personas_filtradas = filter(lambda p: p.id in id_personas, personas)

    return (p for p in personas_filtradas)

def personas_que_vieron_funciones(personas: Generator, reservas: Generator, funciones: Generator) -> Generator:
    id_funciones = {f.id for f in funciones}

    reservas_filtradas = filter(
        lambda r: r.id_funcion in id_funciones, reservas)
    id_personas = {r.id_persona for r in reservas_filtradas}

    # Asumo que nadie va a pedir 2 reservas al mismo tiempo
    personas_filtradas = filter(lambda p: p.id in id_personas, personas)

    return (p for p in personas_filtradas)

# Bien curioso el nombre de la función
# Jsjjsjs que enredo
def nombres_butacas_altas(generador_personas: Generator, generador_peliculas: Generator, generador_reservas: Generator,
                          generador_funciones: Generator, titulo: str, horario: int):

    funciones = funciones_presentando_titulo(
        generador_peliculas, generador_funciones, titulo)

    funciones_en_horario = filter(lambda f: f.horario == horario, funciones)

    personas = personas_que_vieron_funciones(
        generador_personas, generador_reservas, funciones_en_horario)

    return (p.nombre for p in personas)

def nombres_persona_genero_mayores(generador_personas: Generator, generador_peliculas: Generator,
                                   generador_reservas: Generator, generador_funciones: Generator, nombre_pelicula: str,
                                   genero: str, edad: int):
    funciones = funciones_presentando_titulo(
        generador_peliculas, generador_funciones, nombre_pelicula)

    personas = personas_que_vieron_funciones(
        generador_personas, generador_reservas, funciones)

    personas_filtradas = filter(
        lambda p: p.genero == genero and p.edad >= edad, personas)

    return {p.nombre for p in personas_filtradas}

def paso_diccionario_generos(diccionario, p):

    if p.genero not in diccionario:
        diccionario[p.genero] = 0

    diccionario[p.genero] += 1

    return diccionario

# Me da demasiada risa que esto puede ser usado para películas y personas
def generos_desde_generador(generador):

    diccionario_final = reduce(paso_diccionario_generos, generador, collections.defaultdict())

    max_frequencia = max(diccionario_final.values())
    filtrados = filter(lambda key: diccionario_final[key] == max_frequencia, diccionario_final.keys())

    generos = [g for g in filtrados]

    return generos

# xd only 3 genders según enunciado
def genero_comun(generador_personas: Generator, generador_peliculas: Generator, generador_reservas: Generator,
                 generador_funciones: Generator, id_funcion: int) -> str:

    # -------- ESTE CÓDIGO ANTES ERA UNA FUNCIÓN PERO ÑEÑEÑE NO DEVUELVA TUPLAS ----------------
    # Asumo con todas las asumiciones que estos siempre van a existir
    funcion = next(filter(lambda f: f.id == id_funcion, generador_funciones))
    pelicula = next(
        filter(lambda p: p.id == funcion.id_pelicula, generador_peliculas))

    personas = personas_que_vieron_funcion(generador_personas, generador_reservas, funcion)
    # -----------------------------------------------------------------------------------------

    generos = generos_desde_generador(personas)

    if len(generos) == 1:
        respuesta = f"En la función {id_funcion} de la película {pelicula.titulo} la mayor parte del público es {generos[0]}."
    elif len(generos) == 2:
        respuesta = f"En la función {id_funcion} de la película {pelicula.titulo} se obtiene que la mayor parte del público es de {generos[0]} y {generos[1]} con la misma cantidad de personas."
    else:  # sus
        respuesta = f"En la función {id_funcion} de la película {pelicula.titulo} se obtiene que la cantidad de personas es igual para todos los géneros."

    return respuesta
def edad_promedio(generador_personas: Generator, generador_peliculas: Generator, generador_reservas: Generator,
                  generador_funciones: Generator, id_funcion: int) -> str:

    # -------- ESTE CÓDIGO ANTES ERA UNA FUNCIÓN PERO ÑEÑEÑE NO DEVUELVA TUPLAS ------------------
    # Asumo con todas las asumiciones que estos siempre van a existir
    funcion = next(filter(lambda f: f.id == id_funcion, generador_funciones))
    pelicula = next(
        filter(lambda p: p.id == funcion.id_pelicula, generador_peliculas))

    personas = personas_que_vieron_funcion(
        generador_personas, generador_reservas, funcion)
    # --------------------------------------------------------------------------------------------

    set_personas = {p for p in personas}

    # >:(
    # suma_y_cantidad = reduce(lambda SyC, p: (SyC[0]+p.edad, SyC[1]+1), personas, (0, 0))

    suma = reduce(lambda S, p: S+p.edad, set_personas, 0)
    cantidad = len(set_personas)

    promedio = int(ceil(suma/cantidad))

    respuesta_final = f"En la función {id_funcion} de la película {pelicula.titulo} la edad promedio del público es {promedio}."

    return respuesta_final

def paso_diccionario_butacas(diccionario, reserva):
    diccionario[reserva.id_funcion] += 1
    return diccionario

# Woah... definitivamente la función más compleja
def obtener_horarios_disponibles(generador_peliculas: Generator, generador_reservas: Generator,
                                 generador_funciones: Generator, fecha_funcion: str, reservas_maximas: int):

    generador_funciones_fecha = filter(
        lambda f: f.fecha == fecha_funcion, generador_funciones)
    set_funciones_fecha = {f for f in generador_funciones_fecha}
    ids_peliculas_fecha = {f.id_pelicula for f in set_funciones_fecha}

    generador_peliculas_en_fecha = filter(
        lambda p: p.id in ids_peliculas_fecha, generador_peliculas)
    mejor_pelicula = reduce(lambda a, b: a if a.rating >
                            b.rating else b, generador_peliculas_en_fecha)

    funciones_de_la_mejor_pelicula_en_la_fecha = filter(
        lambda f: f.id_pelicula == mejor_pelicula.id, set_funciones_fecha)
    ids_funciones_de_la_mejor_pelicula_en_la_fecha = {
        f.id for f in funciones_de_la_mejor_pelicula_en_la_fecha}

    reservas_de_la_mejor_pelicula_en_la_fecha = filter(
        lambda r: r.id_funcion in ids_funciones_de_la_mejor_pelicula_en_la_fecha, generador_reservas)

    diccionario_default = {
        f_id: 0 for f_id in ids_funciones_de_la_mejor_pelicula_en_la_fecha}

    diccionario_butacas = reduce(paso_diccionario_butacas, reservas_de_la_mejor_pelicula_en_la_fecha, diccionario_default)
    pares_disponibles = filter(lambda d: d[1] < reservas_maximas, diccionario_butacas.items())

    ids_funciones_buenas = {d[0] for d in pares_disponibles}
    funciones_buenas = filter(lambda f: f.id in ids_funciones_buenas, set_funciones_fecha)

    horarios = {f.horario for f in funciones_buenas}

    return horarios

def personas_no_asisten(generador_personas: Generator, generador_reservas: Generator,
                        generador_funciones: Generator, fecha_inicio: str, fecha_termino: str):
    # Formato AAAA-MM-DD
    funciones_fecha_normalizada = normalizar_fechas(generador_funciones)
    # Usaremos el hecho que python permite comparar string lexicograficamente
    fecha_inicio = normalizar_fecha(DD_MM_AA(fecha_inicio))
    fecha_termino = normalizar_fecha(DD_MM_AA(fecha_termino))
    # Es la línea de código más trucha que he hecho todo el curso
    funciones_dentro = filter(lambda f: (
        fecha_inicio <= f.fecha <= fecha_termino), funciones_fecha_normalizada)

    # El set no se consume al ser usado
    set_personas = {p for p in generador_personas}
    personas_que_asistieron = personas_que_vieron_funciones(
        set_personas, generador_reservas, funciones_dentro)

    set_asistieron = {p for p in personas_que_asistieron}
    personas_que_no_asistieron = set_personas.difference(set_asistieron)
    return (p for p in personas_que_no_asistieron)