class MundoMGFIVE:

    def __init__(self):
        self.pais = "República Dominicana"
        self.zona_inicial = "Sabana Perdida"
        self.lugares = [
            "Sabana Perdida",
            "Los Mina",
            "Villa Mella",
            "Piantini",
            "Zona Colonial",
            "Malecón",
            "Boca Chica",
            "San Juan"
        ]

    def mostrar_mundo(self):
        print("=== MUNDO DE MGFIVE ===")
        print(f"País: {self.pais}")
        print(f"Zona inicial: {self.zona_inicial}")
        print("Lugares del mapa:")

        for lugar in self.lugares:
            print("-", lugar)


if __name__ == "__main__":
    mundo = MundoMGFIVE()
    mundo.mostrar_mundo()