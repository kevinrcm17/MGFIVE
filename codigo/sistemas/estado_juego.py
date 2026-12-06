class EstadoJuego:

    def __init__(self):
        self.juego_activo = False
        self.partida_iniciada = False
        self.modo = "Un jugador"

    def mostrar_estado(self):
        print("=== ESTADO DE MGFIVE ===")
        print("Juego activo:", self.juego_activo)
        print("Partida iniciada:", self.partida_iniciada)
        print("Modo:", self.modo)


if __name__ == "__main__":
    sistema = EstadoJuego()
    sistema.mostrar_estado()