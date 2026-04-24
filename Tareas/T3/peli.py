import api
import requests

# Oye pero perdoname, como tan ****** como para copiar la actividad 5 pooooo
# Acaso tienen un compilado con actividades/tareas base y les dio flojera eligir otro
# AJDKSJASDJSADJKDSAJKDASJKDASJKASJDKASJDJASDJDSAKJDASJKDASJKASDJKDSA
# Bueno se aprecia el tiempo libre =)


class Peliculas:

    def __init__(self, host, port):
        self.base = f"http://{host}:{port}"

    # XD literal *casi copy paste de la AC5
    def saludar(self) -> dict:
        respuesta = requests.get(self.base)

        diccionario = dict()

        diccionario["saludo"] = respuesta.json()["result"]
        diccionario["status-code"] = respuesta.status_code
        return diccionario

    def verificar_informacion(self, pelicula: str) -> bool:
        respuesta = requests.get(f"{self.base}/peliculas")

        peliculas = respuesta.json()["result"]

        return (pelicula in peliculas)

    def dar_informacion(self, pelicula: str) -> dict:
        enviado = {"pelicula": pelicula}
        respuesta = requests.get(f"{self.base}/informacion", params=enviado)

        diccionario = dict()
        diccionario["mensaje"] = respuesta.json()["result"]
        diccionario["status-code"] = respuesta.status_code
        return diccionario

    # wtf el copy paste de la actividad adjkkdasjkdasjkasdjk
    # JADSJDASKJDASJDASJKDASJKASJKASKJDASKJDAS Paso, ni siquiera leí el enunciado
    def dar_informacion_aleatoria(self) -> dict:
        respuesta = requests.get(f"{self.base}/aleatorio")

        retornable = {"status-code": respuesta.status_code,
                      "mensaje": respuesta.json()["result"]}

        if respuesta.status_code != 200:
            return retornable

        enlace_2 = respuesta.json()["result"]
        respuesta2 = requests.get(enlace_2)

        retornable["status-code"] = respuesta2.status_code
        retornable["mensaje"] = respuesta2.json()["result"]

        return retornable

    def agregar_informacion(self, pelicula: str, sinopsis: str, access_token: str) -> dict:
        encabezado = {"Authorization": access_token}

        enviado = {"pelicula": pelicula, "sinopsis": sinopsis}

        resultado = requests.post(
            f"{self.base}/update", data=enviado, headers=encabezado)

        if resultado.status_code == 401:
            return "Agregar pelicula no autorizado"
        elif resultado.status_code == 400:
            return resultado.json()["result"]
        else:
            return "La base de la API ha sido actualizada"

    def actualizar_informacion(self, pelicula: str, sinopsis: str, access_token: str) -> dict:
        encabezado = {"Authorization": access_token}

        enviado = {"pelicula": pelicula, "sinopsis": sinopsis}

        resultado = requests.patch(
            f"{self.base}/update", data=enviado, headers=encabezado)

        if resultado.status_code == 401:
            return "Editar información no autorizado"
        elif resultado.status_code == 200:
            return "La base de la API ha sido actualizada"
        else:
            return resultado.json()["result"]

    def eliminar_pelicula(self, pelicula: str, access_token: str) -> dict:
        encabezado = {"Authorization": access_token}

        enviado = {"pelicula": pelicula}

        respuesta = requests.delete(
            f"{self.base}/remove", data=enviado, headers=encabezado)

        if respuesta.status_code == 401:
            # Enunciado cuanto te detesto
            return "Eliminar pelicula no autorizado"
        elif respuesta.status_code == 200:
            return "La base de la API ha sido actualizada"
        else:
            return respuesta.json()["result"]


if __name__ == "__main__":
    HOST = "localhost"
    PORT = 4444
    DATABASE = {
        "Mamma Mia": "Mamma Mia es una Comedia musical con ABBA",
        "Monsters Inc": "Monsters Inc trata sobre monstruos que asustan, niños y risas",
        "Incredibles": "Incredibles trata de una familia de superhéroes que salva el mundo",
        "Avengers": "Avengers trata de superhéroes que luchan contra villanos poderosos",
        "Titanic": "Titanic es sobre amor trágico en el hundimiento del Titanic",
        "Akira": "Akira es una película de ciencia ficción japonesa con poderes psíquicos",
        "High School Musical": "High School Musical es un drama musical adolescente en East High",
        "The Princess Diaries": "The Princess Diaries es sobre Mia, una joven que descubre que es"
        "princesa de Genovia",
        "Iron Man": "Iron Man trata sobre un hombre construye traje de alta tecnología "
        "para salvar al mundo",
        "Tarzan": "Tarzan es sobre un hombre criado por simios en la jungla",
        "The Pianist": "The Pianist es sobre un músico judío que sobrevive en Varsovia"
        " durante el Holocausto",
    }
    thread = api.Server(HOST, PORT, DATABASE)
    thread.start()

    Peliculas = Peliculas(HOST, PORT)
    print(Peliculas.saludar())
    print(Peliculas.dar_informacion_aleatoria())
    print(Peliculas.actualizar_informacion("Titanic", "Titanic es sobre amor trágico inspitado"
                                           " en el historico hundimiento del Titanic", "tereiic2233"))
    print(Peliculas.verificar_informacion("Tarzan"))
    print(Peliculas.dar_informacion("The Princess Diaries"))
    print(Peliculas.dar_informacion("Monsters Inc"))
    print(Peliculas.agregar_informacion("Matilda", "Matilda es sobre una niña con poderes"
                                        "telequinéticos que enfrenta a su malvada directora",
                                        "tereiic2233"))
    print(Peliculas.dar_informacion("Matilda"))
