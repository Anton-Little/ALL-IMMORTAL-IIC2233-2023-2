# Autor: Anton Little
# Suerte revisando robotito

from abc import ABC, abstractmethod
import random


class Vehiculo(ABC):
    identificador = 0

    def __init__(self, rendimiento, marca, energia=120, *args, **kwargs) -> None:
        self.rendimiento = rendimiento
        self.marca = marca
        self._energia = energia
        self.identificador = Vehiculo.identificador

        Vehiculo.identificador += 1

    @abstractmethod
    def recorrer(self, kilometros) -> None:
        pass
    
    @property
    def autonomia(self) -> float:
        return self.energia * self.rendimiento

    @property
    def energia(self) -> int:
        return self._energia

    @energia.setter
    def energia(self, valor):
        self._energia = valor

        if self._energia < 0:
            self._energia = 0




class AutoBencina(Vehiculo):

    def __init__(self, bencina_favorita, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.bencina_favorita = bencina_favorita

    def recorrer(self, kilometros) -> str:

        recorribles = self.autonomia
        
        L = 0
        numero = kilometros
        if recorribles >= kilometros:
            L = kilometros//self.rendimiento

            self.energia = self.energia - L
        else:
            numero = recorribles

            L = self.energia

            self.energia = 0
        
        return f"Anduve por {numero}Km y gasté {L}L de bencina"


class AutoElectrico(Vehiculo):
    def __init__(self, vida_util_bateria, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.vida_util_bateria = vida_util_bateria

    def recorrer(self, kilometros) -> str:
        recorribles = self.autonomia
        
        K = 0
        numero = kilometros
        if recorribles >= kilometros:
            K = kilometros//self.rendimiento

            self.energia = self.energia - K
        else:
            numero = recorribles

            K = self.energia

            self.energia = 0

        return f"Anduve por {numero}Km y gasté {K}W de energía eléctrica"



class Camioneta(AutoBencina):
    def __init__(self, capacidad_maleta, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.capacidad_maleta = capacidad_maleta

class FaitHibrido(AutoBencina, AutoElectrico):
    
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(vida_util_bateria=5, *args, **kwargs) # Problema del diamante y todo eso

    def recorrer(self, kilometros) -> str:
        mitad1 = kilometros/2
        mitad2 = kilometros/2

        msg1 = AutoBencina.recorrer(self, mitad1)
        msg2 = AutoElectrico.recorrer(self, mitad2)

        return msg1 + msg2

class Telsa(AutoElectrico):
    # No init wow

    def recorrer(self, kilometros) -> str:
        msg = super().recorrer(kilometros) + "de forma inteligente"
        return msg




if __name__ == '__main__':
    print("> > >")
    
    auto = AutoBencina(bencina_favorita=97, rendimiento=11, marca='chev', energia=100)
    resultado = auto.recorrer(99)
    #self.assertEqual(auto.energia, 91)
    #self.assertEqual(resultado, 'Anduve por 99Km y gasté 9L de bencina')

    print(auto.energia)
    print(resultado)

    print("< < <")