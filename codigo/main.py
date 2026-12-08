from config import (
    NOMBRE_JUEGO,
    ESLOGAN,
    VERSION,
    IDIOMA,
    PAIS,
)


def iniciar_mgfive():
    print("=" * 45)
    print(NOMBRE_JUEGO)
    print(ESLOGAN)
    print("=" * 45)

    print("\n=== INICIANDO EL PROYECTO ===")
    print("Versión:", VERSION)
    print("Idioma:", IDIOMA)
    print("País:", PAIS)
    print("\nAbriendo el prototipo jugable...")

    # Importar la ventana inicia el ciclo principal de Pygame.
    # Se importa aquí para que el juego solo arranque al ejecutar main.py.
    import ventana  # noqa: F401


if __name__ == "__main__":
    iniciar_mgfive()
