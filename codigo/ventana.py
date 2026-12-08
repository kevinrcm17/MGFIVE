import pygame
import sys

from mundo.mapa import MundoMGFIVE
from personajes.mynor import PersonajePrincipal

pygame.init()

ANCHO = 1000
ALTO = 700

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("MGFIVE - Sabana Perdida")

reloj = pygame.time.Clock()

BLANCO = (245, 245, 245)
FONDO_HUD = (20, 24, 34)

fuente = pygame.font.SysFont("Arial", 19, bold=True)
titulo = pygame.font.SysFont("Arial", 28, bold=True)
pequena = pygame.font.SysFont("Arial", 15)


def texto(mensaje, x, y, tipo=fuente, color=BLANCO):
    imagen = tipo.render(mensaje, True, color)
    pantalla.blit(imagen, (int(x), int(y)))


mundo = MundoMGFIVE()
mynor = PersonajePrincipal(x=640, y=405)

# Cámara inicial centrada en Mynor
cam_x = mynor.x - ANCHO // 2
cam_y = mynor.y - ALTO // 2

ejecutando = True

while ejecutando:

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False
        elif evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:
                mynor.saltar()

    teclas = pygame.key.get_pressed()
    mynor.actualizar(teclas, mundo)

    # Seguimiento suave de la cámara dentro de los límites del mapa
    objetivo_cam_x = max(0, min(mundo.ancho - ANCHO, mynor.x - ANCHO // 2))
    objetivo_cam_y = max(0, min(mundo.alto - ALTO, mynor.y - ALTO // 2))
    cam_x += (objetivo_cam_x - cam_x) * 0.14
    cam_y += (objetivo_cam_y - cam_y) * 0.14

    # Dibujar mundo y personaje con desplazamiento de cámara
    mundo.dibujar(pantalla, cam_x, cam_y, pequena)
    mynor.dibujar(pantalla, cam_x, cam_y, pequena)

    # HUD superior e inferior
    pygame.draw.rect(pantalla, FONDO_HUD, (15, 12, 330, 62), border_radius=8)
    texto("MGFIVE", 26, 16, titulo)
    texto(
        f"{mundo.zona_inicial} | Estado: {mynor.estado_movimiento()}",
        26, 48, pequena
    )

    pygame.draw.rect(pantalla, FONDO_HUD, (15, ALTO - 42, 470, 30), border_radius=6)
    texto(
        "MOVER: WASD/FLECHAS | CORRER: SHIFT | SALTAR: ESPACIO",
        25, ALTO - 35, pequena
    )

    pygame.display.flip()
    reloj.tick(60)

pygame.quit()
sys.exit()