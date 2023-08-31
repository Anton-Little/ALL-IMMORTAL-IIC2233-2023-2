class PiezaExplosiva:
    def __init__(self, alcance: int, tipo: str, posicion: list) -> None:
        self.alcance = alcance
        self.tipo = tipo
        self.posicion = posicion

    def __str__(self) -> str:
        fila, columna = self.posicion
        texto = f"Soy la pieza {self.tipo}{self.alcance}\n"
        texto += f"\tEstoy en la fila {fila} y columna {columna}\n"
        return texto

    def verificar_alcance(self, fila: int, columna: int) -> bool:
        x = self.posicion[1]
        y = self.posicion[0]

        misma_columna = (x == columna)
        misma_fila = (y == fila)

        if self.tipo == "V":
            return misma_columna
        elif self.tipo == "H":
            return misma_fila
        elif self.tipo == "R":
            self_d1 = x + y
            fc_d1 = fila + columna

            self_d2 = x - y
            fc_d2 = columna - fila

            misma_diagonal1 = (self_d1 == fc_d1)
            misma_diagonal2 = (self_d2 == fc_d2)

            return (misma_columna or misma_fila or misma_diagonal1 or misma_diagonal2)

        print("Pieza no reconocida: '{self.tipo}'")
        error = 1/0

'''
def test_PE():
    pieza3 = PiezaExplosiva(11, "H", [4, 3])
    print(str(pieza3))

    for y in range(8):
        row = []
        for x in range(8):
            c = ["-", "1"][pieza3.verificar_alcance(y, x)]

            if y == pieza3.posicion[0] and x == pieza3.posicion[1]:
                c = pieza3.tipo

            row.append(c)

        print(*row)

if __name__ == "__main__":
    """
    Ejemplos:

    Dado el siguiente tablero
    [
        ["--", "V2", "PP", "--", "H2"],
        ["H3", "--", "--", "PP", "R11"]
    ]

    """
    # Ejemplo 1 - Pieza R11
    pieza_1 = PiezaExplosiva(11, "R", [1, 4])
    print(str(pieza_1))

    # Ejemplo 2 - Pieza V2
    pieza_2 = PiezaExplosiva(2, "V", [0, 1])
    print(str(pieza_2))

    test_PE()
'''


