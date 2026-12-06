from config import (
    NOMBRE_JUEGO,
    ESLOGAN,
    PROTAGONISTA,
    VERSION,
    IDIOMA,
    PAIS
)

from mundo.mapa import MundoMGFIVE
from personajes.mynor import PersonajePrincipal
from vehiculos.vehiculos import Vehiculo
from misiones.misiones import SistemaMisiones
from sistemas.estado_juego import EstadoJuego


def iniciar_mgfive():

    print("=" * 45)
    print(NOMBRE_JUEGO)
    print(ESLOGAN)
    print("=" * 45)

    print("\n=== INFORMACIÓN DEL PROYECTO ===")
    print("Protagonista:", PROTAGONISTA)
    print("Versión:", VERSION)
    print("Idioma:", IDIOMA)
    print("País:", PAIS)

    mundo = MundoMGFIVE()
    mundo.mostrar_mundo()

    personaje = PersonajePrincipal()
    personaje.mostrar_personaje()

    vehiculo = Vehiculo("Honda", "Accord 2.0", "Automóvil")
    vehiculo.mostrar_informacion()

    misiones = SistemaMisiones()
    misiones.mostrar_misiones()

    estado = EstadoJuego()
    estado.mostrar_estado()

    print("\nMGFIVE: todos los módulos están conectados.")


if __name__ == "__main__":
    iniciar_mgfive()