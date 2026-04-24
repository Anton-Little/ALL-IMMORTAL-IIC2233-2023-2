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
        # Con la información entregada no veo posible verificar si (fila, columna) pertenece al tablero :(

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
        return None
