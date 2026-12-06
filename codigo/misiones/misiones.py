class SistemaMisiones:

    def __init__(self):
        self.misiones = [
            {
                "numero": 1,
                "nombre": "Primera misión",
                "estado": "Disponible"
            },
            {
                "numero": 2,
                "nombre": "Segunda misión",
                "estado": "Bloqueada"
            }
        ]

    def mostrar_misiones(self):
        print("=== MISIONES MGFIVE ===")

        for mision in self.misiones:
            print(
                mision["numero"],
                "-",
                mision["nombre"],
                "-",
                mision["estado"]
            )


if __name__ == "__main__":
    sistema = SistemaMisiones()
    sistema.mostrar_misiones()