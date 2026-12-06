class PersonajePrincipal:

    def __init__(self):
        self.nombre = "Mynor"
        self.rol = "Protagonista"
        self.ubicacion = "Sabana Perdida"
        self.dinero = 0
        self.vehiculo = None

    def mostrar_personaje(self):
        print("=== PERSONAJE PRINCIPAL ===")
        print("Nombre:", self.nombre)
        print("Rol:", self.rol)
        print("Ubicación:", self.ubicacion)
        print("Dinero:", self.dinero)
        print("Vehículo:", self.vehiculo)


if __name__ == "__main__":
    personaje = PersonajePrincipal()
    personaje.mostrar_personaje()