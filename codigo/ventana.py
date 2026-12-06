import pygame
import sys

pygame.init()

ANCHO = 1000
ALTO = 700

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("MGFIVE - Mynor")

reloj = pygame.time.Clock()

FONDO = (39, 47, 65)
CALLE = (112, 123, 143)
EDIFICIO = (57, 65, 82)
BORDE = (85, 96, 115)
BLANCO = (245, 245, 245)
ROJO = (190, 45, 45)

fuente = pygame.font.SysFont("Arial", 19, bold=True)
titulo = pygame.font.SysFont("Arial", 30, bold=True)
pequena = pygame.font.SysFont("Arial", 15)

jugador_x = 500
jugador_y = 350
velocidad = 4


def texto(mensaje, x, y, tipo=fuente, color=BLANCO):
    imagen = tipo.render(mensaje, True, color)
    pantalla.blit(imagen, (int(x), int(y)))


def dibujar_mynor(x, y):
    x = int(x)
    y = int(y)

    piel = (190, 145, 110)
    piel_sombra = (135, 91, 67)
    cabello = (30, 22, 18)
    gorra = (25, 25, 30)
    sudadera = (30, 48, 105)
    sudadera_sombra = (20, 34, 75)
    pantalon = (38, 39, 48)
    pantalon_sombra = (25, 26, 33)
    tenis = (225, 225, 220)
    suela = (35, 35, 35)

    # Sombra debajo de Mynor
    pygame.draw.ellipse(
        pantalla, (25, 29, 40),
        (x - 19, y + 27, 38, 9)
    )

    # Piernas del pantalón holgado
    pygame.draw.polygon(
        pantalla, pantalon,
        [
            (x - 11, y + 3),
            (x - 1, y + 5),
            (x - 5, y + 27),
            (x - 17, y + 27)
        ]
    )

    pygame.draw.polygon(
        pantalla, pantalon,
        [
            (x + 1, y + 5),
            (x + 11, y + 3),
            (x + 17, y + 27),
            (x + 5, y + 27)
        ]
    )

    # Detalles del pantalón
    pygame.draw.line(
        pantalla, pantalon_sombra,
        (x, y + 8), (x, y + 20), 2
    )

    # Tenis
    pygame.draw.ellipse(
        pantalla, suela,
        (x - 21, y + 24, 19, 10)
    )
    pygame.draw.ellipse(
        pantalla, tenis,
        (x - 20, y + 22, 18, 9)
    )

    pygame.draw.ellipse(
        pantalla, suela,
        (x + 2, y + 24, 19, 10)
    )
    pygame.draw.ellipse(
        pantalla, tenis,
        (x + 3, y + 22, 18, 9)
    )

    # Brazos y mangas
    pygame.draw.line(
        pantalla, sudadera_sombra,
        (x - 10, y - 17), (x - 19, y + 1), 11
    )
    pygame.draw.line(
        pantalla, sudadera_sombra,
        (x + 10, y - 17), (x + 19, y + 1), 11
    )

    # Manos
    pygame.draw.circle(
        pantalla, piel,
        (x - 19, y + 4), 5
    )
    pygame.draw.circle(
        pantalla, piel,
        (x + 19, y + 4), 5
    )

    # Sudadera ancha
    pygame.draw.polygon(
        pantalla, sudadera,
        [
            (x - 10, y - 23),
            (x + 10, y - 23),
            (x + 15, y - 4),
            (x + 12, y + 10),
            (x - 12, y + 10),
            (x - 15, y - 4)
        ]
    )

    # Bolsillo de la sudadera
    pygame.draw.line(
        pantalla, sudadera_sombra,
        (x - 9, y + 3), (x + 9, y + 3), 2
    )

    # Cordones de la capucha
    pygame.draw.line(
        pantalla, BLANCO,
        (x - 3, y - 17), (x - 4, y - 7), 1
    )
    pygame.draw.line(
        pantalla, BLANCO,
        (x + 3, y - 17), (x + 4, y - 7), 1
    )

    # Cuello
    pygame.draw.rect(
        pantalla, piel,
        (x - 5, y - 29, 10, 9)
    )

    # Cabeza
    pygame.draw.ellipse(
        pantalla, piel,
        (x - 10, y - 45, 20, 22)
    )

    # Orejas
    pygame.draw.circle(pantalla, piel, (x - 10, y - 34), 3)
    pygame.draw.circle(pantalla, piel, (x + 10, y - 34), 3)

    # Gorra urbana
    pygame.draw.arc(
        pantalla, gorra,
        (x - 11, y - 49, 22, 17),
        3.14, 6.28, 7
    )
    pygame.draw.line(
        pantalla, gorra,
        (x - 10, y - 42), (x + 13, y - 42), 5
    )
    pygame.draw.line(
        pantalla, gorra,
        (x + 3, y - 42), (x + 15, y - 40), 3
    )

    # Rostro sencillo
    pygame.draw.circle(
        pantalla, cabello,
        (x - 4, y - 34), 1
    )
    pygame.draw.circle(
        pantalla, cabello,
        (x + 4, y - 34), 1
    )

    # Etiqueta
    texto("Mynor", x + 23, y - 43, pequena)


ejecutando = True

while ejecutando:

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
        jugador_x -= velocidad
    if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
        jugador_x += velocidad
    if teclas[pygame.K_UP] or teclas[pygame.K_w]:
        jugador_y -= velocidad
    if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:
        jugador_y += velocidad

    jugador_x = max(25, min(ANCHO - 25, jugador_x))
    jugador_y = max(55, min(ALTO - 40, jugador_y))

    pantalla.fill(FONDO)

    edificios = [
        (25, 35, 180, 85), (225, 35, 160, 85),
        (410, 35, 150, 85), (740, 35, 190, 85),
        (25, 175, 150, 75), (200, 175, 180, 75),
        (410, 175, 150, 75), (740, 175, 190, 75),
        (25, 315, 170, 75), (220, 315, 170, 75),
        (410, 315, 150, 75), (740, 315, 190, 75),
        (25, 455, 170, 70), (220, 455, 170, 70),
        (410, 455, 150, 70), (740, 455, 190, 70),
        (25, 585, 170, 65), (220, 585, 170, 65),
        (410, 585, 150, 65), (740, 585, 190, 65)
    ]

    for ex, ey, ancho, alto in edificios:
        pygame.draw.rect(
            pantalla, EDIFICIO, (ex, ey, ancho, alto)
        )
        pygame.draw.rect(
            pantalla, BORDE, (ex, ey, ancho, alto), 2
        )

    calles = [
        (125, "HERMANAS MIRABAL"),
        (215, "ANACAONA"),
        (305, "PROGRESO"),
        (395, "MA. T. SANCHEZ"),
        (485, "CALLE 30"),
        (555, "CALLE 28"),
        (625, "RP. 24")
    ]

    for cy, nombre in calles:
        pygame.draw.rect(
            pantalla, CALLE, (0, cy, ANCHO, 28)
        )
        texto(nombre, 35, cy + 5, pequena)

    pygame.draw.rect(pantalla, CALLE, (590, 0, 28, ALTO))
    pygame.draw.rect(pantalla, CALLE, (760, 0, 28, ALTO))

    texto("R. M. MELLA", 595, 25, pequena)
    texto("STGO. DUARTE", 795, 25, pequena)

    pygame.draw.rect(pantalla, ROJO, (810, 145, 145, 55))
    pygame.draw.rect(pantalla, BLANCO, (810, 145, 145, 55), 3)

    texto("BLOQUE DEL CORO", 812, 155, pequena)
    texto("Mynor - Ceky - Abrah", 812, 177, pequena)

    dibujar_mynor(jugador_x, jugador_y)

    texto("MGFIVE", 25, 15, titulo)
    texto("MOVER: FLECHAS O WASD", 25, 665, pequena)

    pygame.display.flip()
    reloj.tick(60)

pygame.quit()
sys.exit()