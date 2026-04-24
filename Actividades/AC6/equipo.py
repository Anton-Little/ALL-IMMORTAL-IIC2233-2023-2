from collections import defaultdict, deque


class Jugador:
    def __init__(self, nombre: str, velocidad: int) -> None:
        self.nombre = nombre
        self.velocidad = velocidad

    def __repr__(self) -> None:
        return f'Jugador: {self.nombre}, Velocidad: {self.velocidad}'


class Equipo:
    def __init__(self) -> None:
        self.jugadores = dict()
        self.dict_adyacencia = defaultdict(list)

    def agregar_jugador(self, id_jugador: int, jugador: Jugador) -> bool:
        '''Agrega un nuevo jugador al equipo.'''
        if id_jugador in self.jugadores:
            return True

        self.jugadores[id_jugador] = jugador
        return False

    def agregar_vecinos(self, id_jugador: int, vecinos: list[int]) -> int:
        '''Agrega una lista de vecinos a un jugador.'''
        if id_jugador not in self.dict_adyacencia:
            self.dict_adyacencia[id_jugador] = list()
            return -1
        
        agregados = 0
        for vecino in vecinos:
            if vecino not in self.dict_adyacencia[id_jugador]:
                self.dict_adyacencia[id_jugador].append(vecino)
                agregados += 1

        return agregados
    
    def amigos_de(self, id_jugador: int) -> list:
        vecinos = self.dict_adyacencia[id_jugador]
        amigos = []

        for vecino_id in vecinos:
            vecinos_del_vecino = self.dict_adyacencia[vecino_id]

            if id_jugador in vecinos_del_vecino:
                amigos.append(vecino_id)

        return amigos
                
    def peor_amigo(self, id_jugador: int) -> Jugador:
        '''Retorna al vecino con la velocidad menos similar.'''
            
        if id_jugador not in self.dict_adyacencia:
            return None
        
        amigos = self.amigos_de(id_jugador)

        max_diff = -1
        peor_amigo_id= None
        for amigo_id in amigos:
            mi_velocidad = self.jugadores[id_jugador].velocidad
            su_velocidad = self.jugadores[amigo_id].velocidad
            diff = abs(mi_velocidad - su_velocidad)

            if diff > max_diff:
                max_diff = diff
                peor_amigo_id = amigo_id

        if peor_amigo_id == None:
            return None

        return self.jugadores[peor_amigo_id]
    
    def min_diff_de_velocidad(self, id_jugador, lista_ids) -> Jugador:
        mi_velocidad = self.jugadores[id_jugador].velocidad

        min_diff = 999999999999999999999999
        mejor_companero_id = None
        for id in lista_ids:
            if id == id_jugador:
                continue

            diff = abs(mi_velocidad - self.jugadores[id].velocidad)

            if diff < min_diff:
                mejor_companero_id = id
                min_diff = diff

        if mejor_companero_id == None:
            return None
        
        return self.jugadores[mejor_companero_id]
        

    def mejor_compañero(self, id_jugador: int) -> Jugador:
        '''Retorna al compañero de equipo con la menor diferencia de velocidad.'''

        return self.min_diff_de_velocidad(id_jugador, self.jugadores)
            
    
    def conocidos_de(self, id_jugador) -> set:
        # A weird search, not sure if DFS or BFS
        recorridos = set()

        por_ver = deque()
        por_ver.append(id_jugador)

        while len(por_ver) > 0:
            current = por_ver.popleft()

            if current not in recorridos:
                # Add neighbours
                vecinos = self.dict_adyacencia[current]
                for vecino in vecinos:
                    por_ver.append(vecino)

            recorridos.add(current)

        return recorridos

    def mejor_conocido(self, id_jugador: int) -> Jugador:
        '''Retorna al conocido con la menor diferencia de velocidad.'''

        return self.min_diff_de_velocidad(id_jugador, self.conocidos_de(id_jugador))
    
    def djisktra_penca(self, S, E):
        if S not in self.jugadores:
            return -1

        # BFS when all weights are 1 => Shortest Path
        recorridos = set()

        por_ver = deque()

        profundidad = 0
        por_ver.append(S)

        while True:
            proximo_nivel = []

            while len(por_ver) > 0:
                current = por_ver.popleft()

                if current == E:
                    return profundidad

                if current not in recorridos:
                    # Add neighbours
                    vecinos = self.dict_adyacencia[current]
                    for vecino in vecinos:
                        proximo_nivel.append(vecino)

                recorridos.add(current)

            por_ver.extend(proximo_nivel)
            profundidad += 1

            if len(por_ver) == 0:
                break

        return -1


    def distancia(self, id_jugador_1: int, id_jugador_2: int) -> int:
        '''Retorna el tamaño del camino más corto entre los jugadores.'''
        return self.djisktra_penca(id_jugador_1, id_jugador_2)

if __name__ == '__main__':
    equipo = Equipo()

    jugadores = {
        0: Jugador('Ana', 1),
        1: Jugador('Antonio', 3),
        2: Jugador('Alfredo', 6),
        3: Jugador('Ariel', 10),
        4: Jugador('4', 10),
        5: Jugador('5', 10),
        6: Jugador('6', 10),
        7: Jugador('7', 10),
        8: Jugador('8', 10),
        9: Jugador('9', 10),
        10: Jugador('10', 10),
        11: Jugador('11', 10),
        12: Jugador('12', 10),
        13: Jugador('13', 10),
    }
    adyacencia = {
        0: [1, 2],
        1: [3, 4],
        2: [0, 5, 6, 7],
        4: [1],
        6: [2],
        8: [9, 10],
        10: [11],
        11: [12],
        12: [13, 14]
    }

    for idj, jugador in jugadores.items():
        equipo.agregar_jugador(id_jugador=idj, jugador=jugador)

    for idj, vecinos in adyacencia.items():
        equipo.agregar_vecinos(id_jugador=idj, vecinos=vecinos)

    for idj, vecinos in adyacencia.items():
        equipo.agregar_vecinos(id_jugador=idj, vecinos=vecinos)

    print(f'El peor amigo de Antonio es {equipo.peor_amigo(1)}') 
    print(f'El mejor compañero de Ana es {equipo.mejor_compañero(0)}')
    
    # -------------------------------------------------
    for ID in range(13):
        print(f"Los conocidos de {ID} son {equipo.conocidos_de(ID)}")

    print(f'El mejor conocido de Alfredo es {equipo.mejor_conocido(2)}')
    
    print(f'La distancia entre 6 y 4 es {equipo.distancia(6, 4)}')
