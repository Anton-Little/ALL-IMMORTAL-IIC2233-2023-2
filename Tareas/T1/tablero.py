from pieza_explosiva import PiezaExplosiva
#from solucionaro import Solucionario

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
        if type(celda) == PiezaExplosiva:
            return True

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

                if type(celda) == PiezaExplosiva:
                    explosivas.append(celda)

                elif self.is_pieza_explosiva(celda):
                    pieza = self.crear_pieza_explosiva(celda, [y, x])
                    
                    explosivas.append(pieza)

        return explosivas
    
    def crear_pieza_explosiva(self, celda, posicion):
        tipo = celda[0]
        alcance = int(celda[1:])

        posicion = [posicion[0], posicion[1]]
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
                    pieza = self.crear_pieza_explosiva(celda, [y, x])
                    row.append(pieza)
                else:
                    row.append(celda)

            new_tablero.append(row)

        return new_tablero

    def celdas_afectadas(self, fila: int, columna: int) -> int:
        celda = self.tablero[fila][columna]

        if not self.is_pieza_explosiva(celda):
            return -1
        
        pieza = celda
        if type(pieza) != PiezaExplosiva:
            pieza = self.crear_pieza_explosiva(celda, [fila, columna])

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


    def reemplazar(self, nombre_nuevo_tablero: str) -> bool:
        directorio = "tableros.txt"

        with open(directorio) as file:
            data = file.read()
            lineas = data.split("\n")


            splits = []
            for linea in lineas:
                splits = linea.split(",")

                nombre = splits[0]

                if nombre != nombre_nuevo_tablero:
                    continue

                # ¡Encontrado!

                new_tablero = self.new_tablero_from_splits(splits)

                self.tablero = new_tablero
                self.dimensiones = [len(self.tablero), len(self.tablero[0])]

                return True

        return False
    
    def new_tablero_from_splits(self, splits):
        num_filas = int(splits[1])
        num_columnas = int(splits[2])
        
        splits = splits[3:]

        new_tablero = []

        for y in range(num_filas):
            row = splits[y*num_columnas:(y+1)*num_columnas]
            
            new_tablero.append(row)

        return new_tablero

    def solucionar(self) -> list:
        S = Solucionario(self)
        solucion = S.solucionar()

        return solucion
    
    def count_vacios(self):
        ancho = self.dimensiones[1]
        alto = self.dimensiones[0]

        counter = 0
        for y in range(alto):
            for x in range(ancho):
                celda = self.tablero[y][x]
                if celda == "--":
                    counter += 1

        return counter

# --------------------- SOLUCIONARIO DEBERÍA IR EN OTRO ARCHIVO --------------------------------------------

ITERACIONES_PER_PRINT = 2 * 10**5

PEON = 1
EXPLOSIVO = 2
VACIO = 0
class Solucionario:

    def __init__(self, tablero: Tablero):
        self.tablero = tablero
        self.tablero_transformado = tablero.tablero_transformado

    def solucionar(self):
        ancho = self.tablero.dimensiones[1]
        alto = self.tablero.dimensiones[0]

        self.len_binario = self.tablero.count_vacios()

        # Ahora contamos en binario para acceder a todos los posibles tableros

        busqueda = 2**self.len_binario
        # 2^20 ≈ 10^6 al borde de lo ejecutable
        if self.len_binario >= 20:
            print(f"Esto podría tomar un buen tiempo: se revisarán 2^{self.len_binario} = {busqueda} posibilidades zZz")
            print("Yo que usted, me iría a preparar un café...")

        for posible in range(busqueda):
            binario_correspondiente = self.crear_binario(posible)

            new_tablero = []

            travesia_index = 0
            for y in range(alto):
                row = []
                for x in range(ancho):
                    celda = self.tablero.tablero[y][x]

                    if celda == "--":
                        colocar_peon = (binario_correspondiente[travesia_index] == "1")
                        if colocar_peon:
                            row.append("PP")
                        else:
                            row.append("--")

                        travesia_index += 1
                    else:
                        row.append(celda)
                
                new_tablero.append(row)

            buen_tablero = self.is_solucion(Tablero(new_tablero))

            if buen_tablero:
                return new_tablero
            
            if (posible+1) % ITERACIONES_PER_PRINT == 0:
                porcentaje = (posible / busqueda) * 100
                print(f"Progreso: {porcentaje:.2f} %")
        
        return []
    
    def crear_binario(self, posible):
        posible_binario = bin(posible)[2:]
        
        num_ceros = self.len_binario - len(posible_binario)
        
        posible_binario = "0" * num_ceros + posible_binario

        return posible_binario
    
    def is_solucion(self, new_tablero):
        # Regla 1
        if not self.cumple_regla1(new_tablero):
            return False
        
        # Regla 2 es implicita en el diseño de la solución

        # Regla 3

        if new_tablero.peones_invalidos > 0:
            return False
        
        return True

    def cumple_regla1(self, new_tablero: Tablero):
        for pieza in new_tablero.get_piezas_explosivas():
            buena_pieza = (pieza.alcance == new_tablero.celdas_afectadas(*pieza.posicion))
            
            if not buena_pieza:
                return False
            
        return True
    
# ----------------------- TESTS -----------------------------------

def test_transformado(test_tablero):
    imprimir_tablero.imprimir_tablero(test_tablero.tablero)

    imprimir_transformado(test_tablero.transformado)
    

def imprimir_transformado(tablero_transformado):
    ancho = len(tablero_transformado[0])
    alto = len(tablero_transformado)
    

    for y in range(alto):
        row = []
        for x in range(ancho):
            celda = tablero_transformado[y][x]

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

def test_solucionar(test_tablero):
    imprimir_tablero.imprimir_tablero(test_tablero.tablero)

    solucion = test_tablero.solucionar()
    print("> Solución:")

    if solucion != None:
        if solucion == []:
            print("No se encontro solución ;(")
        else:
            imprimir_tablero.imprimir_tablero(solucion)
    else:
        print("solucion == None!?")


import imprimir_tablero
if __name__ == "__main__":
    test_tablero_str = [["H3", "--", "--"],
                        ["H1", "--", "--"],
                        ["V4", "H3", "--"],
                        ["--", "--", "R5"]]
    
    test_tablero_str2 = [["H3", "V3", "PP"], 
                         ["R6", "PP", "R5"]]
    
    test_tablero = Tablero(test_tablero_str)

    imprimir_tablero.imprimir_tablero(test_tablero.tablero)

    resultado = test_tablero.reemplazar("test_35")

    print(["No existe tal tablero ;(", "Cargado!"][resultado])

    imprimir_tablero.imprimir_tablero(test_tablero.tablero)