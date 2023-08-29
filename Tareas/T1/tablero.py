from pieza_explosiva import PiezaExplosiva

class Tablero:
    def __init__(self, tablero: list) -> None:
        #                      filas         columnas
        self.dimensiones = [len(tablero), len(tablero[0])]
        self.tablero = tablero

    @property
    def desglose(self) -> list:
        explosivas = 0
        peones = 0
        celdas_vacias = 0

        ancho = self.dimensiones[1]
        alto = self.dimensiones[0]

        for y in range(alto):
            for x in range(ancho):
                celda = self.tablero[y][x]

                if self.is_pieza_explosiva(celda):
                    explosivas += 1
                elif celda == "PP":
                    peones += 1
                elif celda == "--":
                    celdas_vacias += 1

        return [explosivas, peones, celdas_vacias]
    
    def is_pieza_explosiva(self, celda):
        return ("V" in celda) or ("H" in celda) or ("R" in celda)

    @property
    def peones_invalidos(self) -> int:
        ancho = self.dimensiones[1]
        alto = self.dimensiones[0]

        contador = 0
        for y in range(alto):
            for x in range(ancho):
                if self.tablero[y][x] != "PP":
                    continue

                if self.contar_peones_vecinos(y, x) > 1:
                    contador += 1

        return contador
  
    def contar_peones_vecinos(self, fila, columna):
        peones = 0

        # Izquierda
        if self.posicion_valida(fila, columna-1):
            if self.tablero[fila][columna-1] == "PP":
                peones += 1

        # Derecha
        if self.posicion_valida(fila, columna+1):
            if self.tablero[fila][columna+1] == "PP":
                peones += 1

        # Abajo
        if self.posicion_valida(fila+1, columna):
            if self.tablero[fila+1][columna] == "PP":
                peones += 1

        # Arriba
        if self.posicion_valida(fila-1, columna):
            if self.tablero[fila-1][columna] == "PP":
                peones += 1

        return peones

    def posicion_valida(self, fila, columna):
        ancho = self.dimensiones[1]
        alto = self.dimensiones[0]

        if columna >= ancho or columna < 0:
            return False
        
        if fila >= alto or fila < 0:
            return False
        
        return True

    @property
    def piezas_explosivas_invalidas(self) -> int:
        ancho = self.dimensiones[1]
        alto = self.dimensiones[0]

        contador_piezas_explosivas_invalidas = 0
        piezas_explosivas = self.get_piezas_explosivas()

        for pieza in piezas_explosivas:
            es_invalida = 0
           
            if pieza.tipo == "V":
                if pieza.alcance > alto:
                    es_invalida = 1

            if pieza.tipo == "H":
                if pieza.alcance > ancho:
                    es_invalida = 1
            
            if pieza.tipo == "R":
                # Si bien podría en todas usar esto, para
                # hacer el programa más rápido decido solo
                # usarlo en el caso de la reina.
                alcanzables = 0

                for y in range(alto):
                    for x in range(ancho):
                        if pieza.verificar_alcance(y, x):
                            alcanzables += 1
                
                if pieza.alcance > alcanzables:
                    es_invalida = 1
            
            #print(f"{str(pieza)} es invalida: {es_invalida}")
            contador_piezas_explosivas_invalidas += es_invalida
            
        return contador_piezas_explosivas_invalidas   

    def get_piezas_explosivas(self):
        explosivas = []

        ancho = self.dimensiones[1]
        alto = self.dimensiones[0]

        for y in range(alto):
            for x in range(ancho):
                celda = self.tablero[y][x]
                if self.is_pieza_explosiva(celda):
                    pieza = self.crear_pieza_explosiva(celda, (y, x))
                    
                    explosivas.append(pieza)

        return explosivas
    
    def crear_pieza_explosiva(self, celda, posicion):
        tipo = celda[0]
        alcance = int(celda[1:])
        pieza = PiezaExplosiva(alcance, tipo, posicion)

        return pieza

    @property
    def tablero_transformado(self) -> list:
        ancho = self.dimensiones[1]
        alto = self.dimensiones[0]

        new_tablero = []
        for y in range(alto):
            row = []
            for x in range(ancho):
                celda = self.tablero[y][x]

                if self.is_pieza_explosiva(celda):
                    pieza = self.crear_pieza_explosiva(celda, (y, x))
                    row.append(pieza)
                else:
                    row.append(celda)

            new_tablero.append(row)

        return new_tablero

    def celdas_afectadas(self, fila: int, columna: int) -> int:
        celda = self.tablero[fila][columna]

        if not self.is_pieza_explosiva(celda):
            return -1
        
        pieza = self.crear_pieza_explosiva(celda, (fila, columna))

        arriba = self.celdas_afectadas_en_direccion((fila, columna), (-1, 0))
        abajo = self.celdas_afectadas_en_direccion((fila, columna), (1, 0))
         
        if pieza.tipo == "V":
            return arriba + abajo + 1
        
        derecha = self.celdas_afectadas_en_direccion((fila, columna), (0, 1))
        izquierda = self.celdas_afectadas_en_direccion((fila, columna), (0, -1))

        if pieza.tipo == "H":
            return izquierda + derecha + 1

        diag11 = self.celdas_afectadas_en_direccion((fila, columna), (1, 1))
        diag12 = self.celdas_afectadas_en_direccion((fila, columna), (1, -1))

        diag21 = self.celdas_afectadas_en_direccion((fila, columna), (-1, 1))
        diag22 = self.celdas_afectadas_en_direccion((fila, columna), (-1, -1))

        if pieza.tipo == "R":
            uff = izquierda + derecha + abajo + arriba + diag11 + diag12 + diag21 + diag22

            return uff + 1
        
        print("Error en celdas afectadas")
        error = 1/0

    # Celdas Afectadas:

    def celdas_afectadas_en_direccion(self, pos, dir):

        _fila = pos[0]
        _columna = pos[1]
        
        celdas_afectadas = -1

        continuar = True
        while continuar:
            celdas_afectadas += 1

            _fila =  _fila + dir[0]
            _columna = _columna + dir[1]

            # No debería tirar error dado a que si la posición no es valida el AND es inmediatamente evaluado como falso
            continuar = (self.posicion_valida(_fila, _columna)) and (self.tablero[_fila][_columna]  != "PP")

        return celdas_afectadas       

    def limpiar(self) -> int:
        ancho = self.dimensiones[1]
        alto = self.dimensiones[0]

        for y in range(alto):
            for x in range(ancho):
                celda = self.tablero[y][x]

                if celda == "PP":
                    self.tablero[y][x] = "--"




    # TODO: Completar este método
    def reemplazar(self, nombre_nuevo_tablero: str) -> bool:
        return None

    # TODO: Completar este método
    def solucionar(self) -> list:
        return None


# ------------------- TESTS ---------------------------------

'''
def test_transformado(test_tablero):
    imprimir_tablero.imprimir_tablero(test_tablero.tablero)

    ancho = test_tablero.dimensiones[1]
    alto = test_tablero.dimensiones[0]

    new_tablero = test_tablero.tablero_transformado
    for y in range(alto):
        row = []
        for x in range(ancho):
            celda = new_tablero[y][x]

            if type(celda) == str:
                row.append(celda)
            else:
                row.append(celda.tipo.lower() + str(celda.alcance))

        print(*row)

def test_limpiar(test_tablero):
    imprimir_tablero.imprimir_tablero(test_tablero.tablero)

    test_tablero.limpiar()

    imprimir_tablero.imprimir_tablero(test_tablero.tablero)

def test_alcances(test_tablero):
    imprimir_tablero.imprimir_tablero(test_tablero.tablero)

    for pieza in test_tablero.get_piezas_explosivas():
        print(f"Alcance {pieza.tipo}{pieza.alcance}: {test_tablero.celdas_afectadas(*pieza.posicion)}")

    imprimir_tablero.imprimir_tablero(test_tablero.tablero)



import imprimir_tablero
if __name__ == "__main__":
    test_tablero_str = [["H2", "--", "--"],
                        ["H1", "PP", "--"],
                        ["PP", "--", "--"],
                        ["--", "--", "R5"]]
    
    test_tablero_str2 = [["H3", "V3", "PP"], 
                         ["R6", "PP", "R5"]]
    
    test_tablero = Tablero(test_tablero_str)

    test_transformado(test_tablero)
'''


