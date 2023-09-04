# Clase encargada de solucionar tableros

'''

from __future__ import annotations
from tablero import Tablero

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
        


'''
