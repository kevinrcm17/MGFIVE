class Vehiculo:

    def __init__(self, marca, modelo, tipo):
        self.marca = marca
        self.modelo = modelo
        self.tipo = tipo

    def mostrar_informacion(self):
        print("Marca:", self.marca)
        print("Modelo:", self.modelo)
        print("Tipo:", self.tipo)


if __name__ == "__main__":
    accord = Vehiculo(
        "Honda",
        "Accord 2.0",
        "Automóvil"
    )

    print("=== VEHÍCULOS MGFIVE ===")
    accord.mostrar_informacion()