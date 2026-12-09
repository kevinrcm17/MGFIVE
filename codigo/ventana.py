import math
import random
import pygame
import sys

from mundo.mapa import MundoMGFIVE
from personajes.mynor import PersonajePrincipal
from vehiculos.vehiculos import Vehiculo
from sistemas.telefono import SistemaTelefono
from sistemas.dialogos import SistemaDialogos
from sistemas.estado_juego import EstadoJuego
from sistemas.npcs_policia import SistemaNPCsYPolicia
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
mynor = PersonajePrincipal(x=290, y=1255)
telefono = SistemaTelefono()
dialogos = SistemaDialogos()
estado = EstadoJuego()
npcs_policia = SistemaNPCsYPolicia()
misiones = SistemaMisiones()

vehiculos = [
    Vehiculo("Yamaha", "RX 115", "Motor", x=365, y=1255, color=(35, 130, 210), angulo=0),
    Vehiculo("Honda", "Accord 2.0", "Automóvil", x=445, y=1255, color=(195, 40, 45), angulo=0),
]

cam_x = mynor.x - ANCHO // 2
cam_y = mynor.y - ALTO // 2


def al_completar_mision():
    misiones.completar_actual(mynor, telefono)
    estado.subir_amistad("Cek", 5)
    estado.subir_amistad("Abrah", 5)


def npc_cercano():
    if mynor.vehiculo is not None:
        return None

    cercanos = []

    for npc in npcs_policia.npcs:
        distancia = math.hypot(npc.x - mynor.x, npc.y - mynor.y)

        if distancia <= 85:
            cercanos.append((distancia, npc))

    if not cercanos:
        return None

    cercanos.sort(key=lambda elemento: elemento[0])
    return cercanos[0][1]


def hablar_con_npc(npc):
    frases = {
        "Cek": [
            "¡Mynor! ¿Qué lo que, bluper?",
            "Dime, loco, ¿qué hacemos ahora?",
            "Tú sabes que estamos activos.",
            "¿Nos montamos pila después?"
        ],
        "Abrah": [
            "¡Mynor! ¿Todo bien?",
            "¿Qué es lo que hay, primo?",
            "Dime, ¿cuál es la vuelta?",
            "Aquí estamos, tranquilo."
        ],
        "Colmadero": [
            "¡Dime, vecino! ¿Qué necesitas?",
            "Por aquí todo tranquilo.",
            "Estamos trabajando, mi hermano."
        ],
        "Vecino": [
            "¿Qué lo que, vecino?",
            "Por aquí estamos, haciendo nuestra vuelta.",
            "Todo bien por el barrio."
        ],
        "Joven del Barrio": [
            "¡Qué lo que, hermano!",
            "¿Todo tranquilo por ahí?",
            "Aquí, pasando el rato."
        ]
    }

    opciones = frases.get(
        npc.nombre,
        ["¡Dime, hermano!", "¿Qué lo que?", "Todo tranquilo por aquí."]
    )

    npc.hablar(random.choice(opciones), 3200)

    if npc.nombre in ("Cek", "Abrah"):
        estado.subir_amistad(npc.nombre, 2)

    estado.notificar(f"Has hablado con {npc.nombre}")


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

            if evento.key == pygame.K_F5:
                estado.guardar_partida(mynor, misiones)

            elif evento.key == pygame.K_F9:
                estado.cargar_partida(mynor, misiones)

            elif evento.key == pygame.K_t:
                telefono.alternar()
                misiones.verificar_evento_telefono(telefono, dialogos)

            elif telefono.abierto and evento.key in (
                pygame.K_UP,
                pygame.K_DOWN,
                pygame.K_RETURN,
                pygame.K_TAB,
                pygame.K_BACKSPACE,
                pygame.K_ESCAPE
            ):
                if evento.key == pygame.K_RETURN and telefono.pestana == "contactos":
                    contacto_sel = telefono.contactos[telefono.indice_seleccion]["nombre"]
                    estado.subir_amistad(contacto_sel, 2)

                telefono.manejar_tecla(evento.key)

            elif evento.key == pygame.K_SPACE and mynor.vehiculo is None:
                mynor.saltar()

            # E conserva las funciones originales.
            elif evento.key == pygame.K_e:
                mision_act = misiones.mision_actual()

                if mision_act is not None and misiones.esta_en_objetivo(mynor.x, mynor.y):
                    dialogos.iniciar(
                        mision_act["dialogo"],
                        al_terminar=al_completar_mision
                    )

                elif mynor.vehiculo is None and estado.interactuar_mundo(mynor):
                    pass

                elif mynor.vehiculo is not None:
                    v = mynor.vehiculo
                    rad = math.radians(v.angulo + 90)

                    salida_x = max(
                        30,
                        min(mundo.ancho - 30, v.x + math.cos(rad) * 38)
                    )

                    salida_y = max(
                        55,
                        min(mundo.alto - 40, v.y + math.sin(rad) * 38)
                    )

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

            # F sirve exclusivamente para conversar con NPCs.
            elif evento.key == pygame.K_f:
                if not telefono.abierto and mynor.vehiculo is None:
                    npc = npc_cercano()

                    if npc is not None:
                        hablar_con_npc(npc)

    teclas = pygame.key.get_pressed()

    if not dialogos.activo:
        for v in vehiculos:
            v.actualizar(teclas, mundo)

        if mynor.vehiculo is None:
            mynor.actualizar(teclas, mundo)

        npcs_policia.actualizar(mynor, estado)

    objetivo_x = mynor.vehiculo.x if mynor.vehiculo else mynor.x
    objetivo_y = mynor.vehiculo.y if mynor.vehiculo else mynor.y

    objetivo_cam_x = max(
        0,
        min(mundo.ancho - ANCHO, objetivo_x - ANCHO // 2)
    )

    objetivo_cam_y = max(
        0,
        min(mundo.alto - ALTO, objetivo_y - ALTO // 2)
    )

    cam_x += (objetivo_cam_x - cam_x) * 0.14
    cam_y += (objetivo_cam_y - cam_y) * 0.14

    mundo.dibujar(pantalla, cam_x, cam_y, pequena)
    estado.dibujar_puntos_mapa(pantalla, cam_x, cam_y, pequena)
    misiones.dibujar_marcador(pantalla, cam_x, cam_y, pequena)

    npcs_policia.dibujar(pantalla, cam_x, cam_y, pequena)

    for v in vehiculos:
        v.dibujar(pantalla, cam_x, cam_y, pequena)

    vehiculo_cercano = None

    if mynor.vehiculo is None:
        mynor.dibujar(pantalla, cam_x, cam_y, pequena)

        for v in vehiculos:
            if v.esta_cerca(mynor.x, mynor.y):
                vehiculo_cercano = v
                break

    npc_visible = npc_cercano()

    if not dialogos.activo:
        aviso = None
        color_aviso = AMARILLO

        if misiones.esta_en_objetivo(mynor.x, mynor.y):
            aviso = "Presiona E para continuar la misión"
            color_aviso = VERDE

        elif vehiculo_cercano is not None:
            aviso = (
                f"Presiona E para subir a: "
                f"{vehiculo_cercano.nombre_completo()} "
                f"({vehiculo_cercano.tipo})"
            )

        elif npc_visible is not None:
            aviso = f"Presiona F para hablar con {npc_visible.nombre}"

        if aviso:
            ancho_aviso = pequena.size(aviso)[0] + 24

            pygame.draw.rect(
                pantalla,
                FONDO_HUD,
                (
                    ANCHO // 2 - ancho_aviso // 2,
                    ALTO - 85,
                    ancho_aviso,
                    32
                ),
                border_radius=6
            )

            texto(
                aviso,
                ANCHO // 2 - ancho_aviso // 2 + 12,
                ALTO - 78,
                pequena,
                color_aviso
            )

    pygame.draw.rect(
        pantalla,
        FONDO_HUD,
        (15, 12, 495, 62),
        border_radius=8
    )

    texto("MGFIVE", 26, 16, titulo)
    texto(f"RD$ {mynor.dinero:,}", 375, 20, fuente, VERDE)

    if mynor.vehiculo:
        vel_kmh = int(abs(mynor.vehiculo.velocidad) * 12)
        extra = " | CALIBRANDO" if mynor.vehiculo.calibrando else ""

        estado_txt = (
            f"Conduciendo: {mynor.vehiculo.nombre_completo()} "
            f"({vel_kmh} km/h){extra}"
        )

    else:
        estado_txt = (
            f"{mundo.zona_inicial} | Estado: "
            f"{mynor.estado_movimiento()}"
        )

    texto(estado_txt, 26, 48, pequena)

    misiones.dibujar_hud(pantalla, fuente, pequena)
    estado.dibujar_hud_relaciones(pantalla, pequena)
    npcs_policia.dibujar_hud_policia(pantalla, ANCHO, pequena)

    pygame.draw.rect(
        pantalla,
        FONDO_HUD,
        (15, ALTO - 42, 900, 30),
        border_radius=6
    )

    if mynor.vehiculo:
        if mynor.vehiculo.tipo.lower() == "motor":
            controles = (
                "CONDUCIR: WASD | CALIBRAR: C | FRENO: ESPACIO "
                "| BAJAR: E | TELÉFONO: T"
            )
        else:
            controles = (
                "CONDUCIR: WASD | FRENO: ESPACIO "
                "| BAJAR: E | TELÉFONO: T"
            )

    else:
        controles = (
            "MOVER: WASD | CORRER: SHIFT | SALTAR: ESPACIO "
            "| ACCIÓN/VEHÍCULO: E | HABLAR: F | TELÉFONO: T"
        )

    texto(controles, 25, ALTO - 35, pequena)

    telefono.dibujar(pantalla, ANCHO, ALTO, fuente, pequena)
    dialogos.dibujar(pantalla, ANCHO, ALTO, fuente, pequena)

    pygame.display.flip()
    reloj.tick(60)

pygame.quit()
sys.exit()