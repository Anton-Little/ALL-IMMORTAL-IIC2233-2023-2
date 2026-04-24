import api
import requests

# Tengo muy claro que este va a tener 3/4 but I don't really care ajkdskads

class Yolanda:

    def __init__(self, host, port):
        self.base = f"http://{host}:{port}"
        # r'' => Raw string
        self.regex_validador_fechas = r'^\d{1,2}\sde\s[a-zA-Z]+\sde\s(?:19|20|)\d{2}\Z'
        self.regex_extractor_signo = r'^L[oa]s\s+([a-zA-Z]+[sS])\s+pueden.+\.$'

    def saludar(self) -> dict:
        answer = requests.get(self.base)

        dictionary = dict()
        dictionary["saludo"] = answer.json()["result"]
        dictionary["status-code"] = answer.status_code
        return dictionary

    def verificar_horoscopo(self, signo: str) -> bool:
        answer = requests.get(f"{self.base}/signos")

        signos = answer.json()["result"]

        return signo in signos

    def dar_horoscopo(self, signo: str) -> dict:
        env = {"signo": signo}

        answer = requests.get(f"{self.base}/horoscopo", params=env)

        retornable = {"status-code": answer.status_code,
        "mensaje": answer.json()["result"]}

        return retornable

    def dar_horoscopo_aleatorio(self) -> dict:
        answer = requests.get(f"{self.base}/aleatorio")

        retornable = {"status-code": answer.status_code,
        "mensaje": answer.json()["result"]}

        if answer.status_code != 200:
            return retornable

        enlace_2 = answer.json()["result"]
        answer2 = requests.get(enlace_2)   

        retornable["status-code"] = answer2.status_code
        retornable["mensaje"] = answer2.json()["result"]

        return retornable
    
    # --------------------------------------------------------------------------

    def agregar_horoscopo(self, signo: str, mensaje: str, access_token: str) -> str:
        heading = {"Authorization": access_token}
        
        env = {"signo": signo, "mensaje": mensaje}
        
        answer = requests.post(f"{self.base}/update", data=env, headers=heading)

        if answer.status_code == 401:
            return "Agregar horóscopo no autorizado"
        elif answer.status_code == 400:
            return answer.json()["result"]
        else:
            return "La base de YolandAPI ha sido actualizada"



    def actualizar_horoscopo(self, signo: str, mensaje: str, access_token: str) -> str:
        heading = {"Authorization": access_token}
        
        env = {"signo": signo, "mensaje": mensaje}
        
        answer = requests.put(f"{self.base}/update", data=env, headers=heading)

        if answer.status_code == 401:
            return "Editar horóscopo no autorizado"
        elif answer.status_code == 400:
            return answer.json()["result"]
        else:
            return "La base de YolandAPI ha sido actualizada"

    def eliminar_signo(self, signo: str, access_token: str) -> str:
        heading = {"Authorization": access_token}
        
        env = {"signo": signo}
        
        answer = requests.delete(f"{self.base}/remove", data=env, headers=heading)

        if answer.status_code == 401:
            return "Eliminar signo no autorizado"
        elif answer.status_code == 400:
            return answer.json()["result"]
        else:
            return "La base de YolandAPI ha sido actualizada"


if __name__ == "__main__":    
    HOST = "localhost"
    PORT = 4444
    DATABASE = {
        "acuario": "Hoy será un hermoso día",
        "leo": "No salgas de casa.... te lo recomiendo",
    }
    thread = api.Server(HOST, PORT, DATABASE)
    thread.start()

    yolanda = Yolanda(HOST, PORT)
    print(yolanda.saludar())
    #print(yolanda.dar_horoscopo_aleatorio())
    #print(yolanda.verificar_horoscopo("acuario"))
    #print(yolanda.verificar_horoscopo("pokemon"))
    #print(yolanda.dar_horoscopo("acuario"))
    #print(yolanda.dar_horoscopo("pokemon"))
    print(yolanda.agregar_horoscopo("a", "aaaaa", "pepaiic2233"))
    print(yolanda.dar_horoscopo("a"))
    
