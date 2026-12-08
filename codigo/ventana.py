import math
import pygame
import sys

from mundo.mapa import MundoMGFIVE
from personajes.mynor import PersonajePrincipal
from vehiculos.vehiculos import Vehiculo
from sistemas.telefono import SistemaTelefono
from sistemas.dialogos import SistemaDialogos
from misiones.misiones import SistemaMisiones

pygame.init()

ANCHO = 1000
ALTO = 700

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("MGFIVE - Sabana Perdida")

reloj = pygame.time.Clock()

BLANCO = (245, 245, 245)
AMARILLO = (255, 220, 90)
VERDE = (90, 225, 135)
FONDO_HUD = (20, 24, 34)

fuente = pygame.font.SysFont("Arial", 19, bold=True)
titulo = pygame.font.SysFont("Arial", 28, bold=True)
pequena = pygame.font.SysFont("Arial", 15)


def texto(mensaje, x, y, tipo=fuente, color=BLANCO):
    imagen = tipo.render(mensaje, True, color)
    pantalla.blit(imagen, (int(x), int(y)))


mundo = MundoMGFIVE()
mynor = PersonajePrincipal(x=640, y=405)
telefono = SistemaTelefono()
dialogos = SistemaDialogos()
misiones = SistemaMisiones()

# Vehículos iniciales en Sabana Perdida
vehiculos = [
    Vehiculo("Honda", "Accord 2.0", "Automóvil", x=720, y=405, color=(195, 40, 45), angulo=0),
    Vehiculo("Yamaha", "RX 115", "Motor", x=820, y=405, color=(35, 130, 210), angulo=0),
]

cam_x = mynor.x - ANCHO // 2
cam_y = mynor.y - ALTO // 2

ejecutando = True

while ejecutando:

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False
        elif evento.type == pygame.KEYDOWN:
            if dialogos.activo:
                if evento.key == pygame.K_RETURN:
                    dialogos.avanzar()
                    if not dialogos.activo and telefono.llamada_entrante:
                        telefono.llamada_entrante = False
                continue

            if evento.key == pygame.K_t:
                telefono.alternar()
                misiones.verificar_evento_telefono(telefono, dialogos)
            elif telefono.abierto and evento.key in (
                pygame.K_UP, pygame.K_DOWN, pygame.K_RETURN,
                pygame.K_TAB, pygame.K_BACKSPACE, pygame.K_ESCAPE
            ):
                telefono.manejar_tecla(evento.key)
            elif evento.key == pygame.K_SPACE and mynor.vehiculo is None:
                mynor.saltar()
            elif evento.key == pygame.K_e:
                mision_act = misiones.mision_actual()
                if mision_act is not None and misiones.esta_en_objetivo(mynor.x, mynor.y):
                    dialogos.iniciar(
                        mision_act["dialogo"],
                        al_terminar=lambda: misiones.completar_actual(mynor, telefono)
                    )
                elif mynor.vehiculo is not None:
                    v = mynor.vehiculo
                    rad = math.radians(v.angulo + 90)
                    salida_x = max(30, min(mundo.ancho - 30, v.x + math.cos(rad) * 38))
                    salida_y = max(55, min(mundo.alto - 40, v.y + math.sin(rad) * 38))
                    mynor.x = salida_x
                    mynor.y = salida_y
                    v.conductor = None
                    mynor.vehiculo = None
                else:
                    for v in vehiculos:
                        if v.esta_cerca(mynor.x, mynor.y):
                            mynor.vehiculo = v
                            v.conductor = mynor
                            mynor.en_aire = False
                            mynor.z = 0.0
                            break

    teclas = pygame.key.get_pressed()

    if not dialogos.activo:
        for v in vehiculos:
            v.actualizar(teclas, mundo)

        if mynor.vehiculo is None:
            mynor.actualizar(teclas, mundo)

    objetivo_x = mynor.vehiculo.x if mynor.vehiculo else mynor.x
    objetivo_y = mynor.vehiculo.y if mynor.vehiculo else mynor.y

    objetivo_cam_x = max(0, min(mundo.ancho - ANCHO, objetivo_x - ANCHO // 2))
    objetivo_cam_y = max(0, min(mundo.alto - ALTO, objetivo_y - ALTO // 2))
    cam_x += (objetivo_cam_x - cam_x) * 0.14
    cam_y += (objetivo_cam_y - cam_y) * 0.14

    mundo.dibujar(pantalla, cam_x, cam_y, pequena)
    misiones.dibujar_marcador(pantalla, cam_x, cam_y, pequena)

    for v in vehiculos:
        v.dibujar(pantalla, cam_x, cam_y, pequena)

    vehiculo_cercano = None
    if mynor.vehiculo is None:
        mynor.dibujar(pantalla, cam_x, cam_y, pequena)
        for v in vehiculos:
            if v.esta_cerca(mynor.x, mynor.y):
                vehiculo_cercano = v
                break

    if not dialogos.activo:
        if misiones.esta_en_objetivo(mynor.x, mynor.y):
            aviso = "Presiona E para continuar la misión"
            ancho_aviso = pequena.size(aviso)[0] + 24
            pygame.draw.rect(
                pantalla, FONDO_HUD,
                (ANCHO // 2 - ancho_aviso // 2, ALTO - 85, ancho_aviso, 32),
                border_radius=6
            )
            texto(aviso, ANCHO // 2 - ancho_aviso // 2 + 12, ALTO - 78, pequena, VERDE)
        elif vehiculo_cercano is not None:
            aviso = f"Presiona E para subir a: {vehiculo_cercano.nombre_completo()} ({vehiculo_cercano.tipo})"
            ancho_aviso = pequena.size(aviso)[0] + 24
            pygame.draw.rect(
                pantalla, FONDO_HUD,
                (ANCHO // 2 - ancho_aviso // 2, ALTO - 85, ancho_aviso, 32),
                border_radius=6
            )
            texto(aviso, ANCHO // 2 - ancho_aviso // 2 + 12, ALTO - 78, pequena, AMARILLO)

    pygame.draw.rect(pantalla, FONDO_HUD, (15, 12, 495, 62), border_radius=8)
    texto("MGFIVE", 26, 16, titulo)
    texto(f"RD$ {mynor.dinero:,}", 375, 20, fuente, VERDE)

    if mynor.vehiculo:
        vel_kmh = int(abs(mynor.vehiculo.velocidad) * 12)
        extra = " | CALIBRANDO" if mynor.vehiculo.calibrando else ""
        estado_txt = f"Conduciendo: {mynor.vehiculo.nombre_completo()} ({vel_kmh} km/h){extra}"
    else:
        estado_txt = f"{mundo.zona_inicial} | Estado: {mynor.estado_movimiento()}"
    texto(estado_txt, 26, 48, pequena)

    misiones.dibujar_hud(pantalla, fuente, pequena)

    pygame.draw.rect(pantalla, FONDO_HUD, (15, ALTO - 42, 740, 30), border_radius=6)
    if mynor.vehiculo:
        if mynor.vehiculo.tipo.lower() == "motor":
            controles = "CONDUCIR: WASD | CALIBRAR: C | FRENO: ESPACIO | ACCIÓN/BAJAR: E | TELÉFONO: T"
        else:
            controles = "CONDUCIR: WASD | FRENO: ESPACIO | ACCIÓN/BAJAR: E | TELÉFONO: T"
    else:
        controles = "MOVER: WASD | CORRER: SHIFT | SALTAR: ESPACIO | ACCIÓN/VEHÍCULO: E | TELÉFONO: T"
    texto(controles, 25, ALTO - 35, pequena)

    telefono.dibujar(pantalla, ANCHO, ALTO, fuente, pequena)
    dialogos.dibujar(pantalla, ANCHO, ALTO, fuente, pequena)

    pygame.display.flip()
    reloj.tick(60)

pygame.quit()
sys.exit()