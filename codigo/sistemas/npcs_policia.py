import math
import random
import pygame


class NPC:

    def __init__(
        self, nombre, x, y, color_ropa,
        gorra=False, ruta=None, velocidad=1.4
    ):
        self.nombre = nombre
        self.x = float(x)
        self.y = float(y)
        self.color_ropa = color_ropa
        self.gorra = gorra

        self.ruta = ruta if ruta else [(x, y)]
        self.indice_punto = 0
        self.velocidad = velocidad

        self.direccion_x = 0
        self.direccion_y = 1
        self.caminando = False
        self.tiempo_animacion = 0

        self.personalidad = random.choice([
            "amigable", "tranquilo", "serio", "hablador", "reservado"
        ])

        self.estado = "normal"
        self.actividad = "paseando"

        self.tiempo_pausa = 0
        self.tiempo_conversacion = 0
        self.objetivo_social = None

        self.mensaje = ""
        self.tiempo_mensaje = 0

        # Evita que todos hablen automáticamente con Mynor.
        self.puede_saludar = nombre in ("Cek", "Abrah")
        self.dentro_radio_jugador = False
        self.proximo_saludo = 0
        self.probabilidad_saludo = 0.55

        self.proximo_descanso = (
            pygame.time.get_ticks() + random.randint(4000, 10000)
        )

        # Actividades y rutinas.
        self.tiempo_inicio = pygame.time.get_ticks()
        self.duracion_actividad = random.randint(35000, 65000)
        self.numero_actividad = random.randint(0, 2)

        self.actividades = [
            "paseando",
            "descansando",
            "haciendo diligencias"
        ]

        self.frases_saludo = [
            "¡Qué lo qué!",
            "¡Dímelo, hermano!",
            "¡Todo bien por ahí!",
            "¡Activo, mi hermano!"
        ]

        self.frases_serio = [
            "¿Qué es lo que?",
            "Todo tranquilo por aquí.",
            "Estoy en lo mío."
        ]

        self.frases_conversacion = [
            "¿Y qué pasó anoche?",
            "La calle está activa hoy.",
            "¿Tú supiste lo que pasó?",
            "Después nos juntamos.",
            "Hay que resolver eso.",
            "¿Qué se cuenta por el barrio?"
        ]

    def hablar(self, frase, duracion=2500):
        self.mensaje = frase
        self.tiempo_mensaje = pygame.time.get_ticks() + duracion

    def actualizar_rutina(self, ahora):
        if ahora - self.tiempo_inicio >= self.duracion_actividad:
            self.tiempo_inicio = ahora
            self.duracion_actividad = random.randint(35000, 65000)

            self.numero_actividad = (
                self.numero_actividad + 1
            ) % len(self.actividades)

            self.actividad = self.actividades[self.numero_actividad]

            if self.actividad == "descansando":
                self.tiempo_pausa = ahora + random.randint(3000, 6500)

    def reaccionar_a_mynor(self, mynor, ahora):
        if mynor is None:
            self.dentro_radio_jugador = False
            return

        distancia = math.hypot(
            mynor.x - self.x,
            mynor.y - self.y
        )

        if distancia > 155:
            self.dentro_radio_jugador = False
            return

        if distancia > 85:
            return

        # Solo se comprueba el saludo al entrar en el área.
        if not self.dentro_radio_jugador:
            self.dentro_radio_jugador = True

            if not self.puede_saludar:
                return

            if ahora < self.proximo_saludo:
                return

            self.proximo_saludo = ahora + random.randint(35000, 55000)

            if random.random() > self.probabilidad_saludo:
                return

            if self.personalidad in ("amigable", "hablador"):
                self.hablar(random.choice(self.frases_saludo), 2400)

            elif self.personalidad == "serio":
                if random.random() < 0.25:
                    self.hablar(random.choice(self.frases_serio), 2200)

    def actualizar(
        self, mynor=None, otros_npcs=None, ahora=None
    ):
        if ahora is None:
            ahora = pygame.time.get_ticks()

        if otros_npcs is None:
            otros_npcs = []

        self.caminando = False

        if ahora > self.tiempo_mensaje:
            self.mensaje = ""

        self.actualizar_rutina(ahora)
        self.reaccionar_a_mynor(mynor, ahora)

        # Mantener conversaciones ya iniciadas.
        if self.tiempo_conversacion > ahora:
            self.estado = "conversando"
            return

        if self.estado == "conversando":
            self.estado = "normal"
            self.objetivo_social = None

        # Pausas naturales.
        if self.tiempo_pausa > ahora:
            self.estado = "descansando"
            return

        # Buscar habitantes cercanos para conversar.
        if (
            self.personalidad in ("amigable", "hablador")
            and ahora > self.proximo_descanso
            and self.tiempo_conversacion <= ahora
        ):
            candidatos = []

            for otro in otros_npcs:
                if otro is self:
                    continue

                if otro.tiempo_conversacion > ahora:
                    continue

                if otro.tiempo_pausa > ahora:
                    continue

                if otro.personalidad not in ("amigable", "hablador"):
                    continue

                distancia = math.hypot(
                    otro.x - self.x,
                    otro.y - self.y
                )

                if 35 < distancia < 75:
                    candidatos.append(otro)

            if candidatos:
                otro = random.choice(candidatos)
                duracion = random.randint(3000, 5500)

                self.estado = "conversando"
                otro.estado = "conversando"

                self.tiempo_conversacion = ahora + duracion
                otro.tiempo_conversacion = ahora + duracion

                self.objetivo_social = otro
                otro.objetivo_social = self

                self.hablar(
                    random.choice(self.frases_conversacion),
                    duracion
                )

                otro.hablar(
                    random.choice(otro.frases_conversacion),
                    duracion
                )

                self.proximo_descanso = ahora + random.randint(
                    12000, 22000
                )

                otro.proximo_descanso = ahora + random.randint(
                    12000, 22000
                )

                return

        # Descansos espontáneos.
        if ahora > self.proximo_descanso:
            self.tiempo_pausa = ahora + random.randint(1000, 2800)

            self.proximo_descanso = ahora + random.randint(
                7000, 14000
            )

            self.estado = "descansando"
            return

        # Movimiento por su ruta.
        if len(self.ruta) <= 1:
            self.estado = "normal"
            return

        objetivo_x, objetivo_y = self.ruta[self.indice_punto]

        dx = objetivo_x - self.x
        dy = objetivo_y - self.y
        distancia = math.hypot(dx, dy)

        if distancia < 6:
            self.indice_punto = (
                self.indice_punto + 1
            ) % len(self.ruta)

            self.tiempo_pausa = ahora + random.randint(600, 1800)
            self.estado = "descansando"
            return

        if distancia > 0:
            self.direccion_x = dx / distancia
            self.direccion_y = dy / distancia

            paso = min(self.velocidad, distancia)

            self.x += self.direccion_x * paso
            self.y += self.direccion_y * paso

            self.caminando = True
            self.estado = "caminando"
            self.tiempo_animacion += 0.18

    def dibujar(self, pantalla, cam_x, cam_y, fuente_pequena):
        sx = int(self.x - cam_x)
        sy = int(self.y - cam_y)

        movimiento = 0

        if self.caminando:
            movimiento = math.sin(self.tiempo_animacion) * 4

        pierna_izq = int(movimiento)
        pierna_der = int(-movimiento)

        pygame.draw.ellipse(
            pantalla,
            (25, 29, 40),
            (sx - 15, sy + 24, 30, 8)
        )

        pygame.draw.rect(
            pantalla,
            (35, 38, 46),
            (sx - 10, sy + 4 + pierna_izq, 8, 22),
            border_radius=3
        )

        pygame.draw.rect(
            pantalla,
            (35, 38, 46),
            (sx + 2, sy + 4 + pierna_der, 8, 22),
            border_radius=3
        )

        pygame.draw.rect(
            pantalla,
            self.color_ropa,
            (sx - 17, sy - 17, 6, 21),
            border_radius=3
        )

        pygame.draw.rect(
            pantalla,
            self.color_ropa,
            (sx + 11, sy - 17, 6, 21),
            border_radius=3
        )

        pygame.draw.rect(
            pantalla,
            self.color_ropa,
            (sx - 12, sy - 20, 24, 26),
            border_radius=6
        )

        pygame.draw.circle(
            pantalla,
            (180, 132, 98),
            (sx, sy - 30),
            9
        )

        if self.gorra:
            pygame.draw.arc(
                pantalla,
                (25, 25, 30),
                (sx - 10, sy - 41, 20, 14),
                3.14,
                6.28,
                6
            )

        etiqueta = fuente_pequena.render(
            self.nombre,
            True,
            (235, 240, 248)
        )

        pantalla.blit(
            etiqueta,
            (sx - etiqueta.get_width() // 2, sy - 56)
        )

        if self.mensaje and pygame.time.get_ticks() < self.tiempo_mensaje:
            texto = fuente_pequena.render(
                self.mensaje,
                True,
                (255, 255, 255)
            )

            ancho = texto.get_width() + 16
            alto = texto.get_height() + 10

            caja = pygame.Rect(
                sx - ancho // 2,
                sy - 88,
                ancho,
                alto
            )

            pygame.draw.rect(
                pantalla,
                (25, 29, 38),
                caja,
                border_radius=7
            )

            pygame.draw.rect(
                pantalla,
                (220, 220, 225),
                caja,
                1,
                border_radius=7
            )

            pantalla.blit(
                texto,
                (caja.x + 8, caja.y + 5)
            )


class PatrullaPolicia:

    def __init__(self, x, y, ruta):
        self.x = float(x)
        self.y = float(y)
        self.ruta = ruta if ruta else [(x, y)]

        self.indice_punto = 0
        self.angulo = 0.0

        self.velocidad_patrulla = 3.2
        self.velocidad_persecucion = 7.4

    def actualizar(self, mynor, nivel_busqueda):
        if nivel_busqueda > 0:
            objetivo_x = mynor.x
            objetivo_y = mynor.y
            velocidad = self.velocidad_persecucion
        else:
            objetivo_x, objetivo_y = self.ruta[self.indice_punto]
            velocidad = self.velocidad_patrulla

        dx = objetivo_x - self.x
        dy = objetivo_y - self.y
        distancia = math.hypot(dx, dy)

        if nivel_busqueda == 0 and distancia < 25:
            self.indice_punto = (
                self.indice_punto + 1
            ) % len(self.ruta)

        elif distancia > 10:
            self.angulo = math.degrees(
                math.atan2(dy, dx)
            )

            self.x += (dx / distancia) * velocidad
            self.y += (dy / distancia) * velocidad

    def dibujar(
        self, pantalla, cam_x, cam_y,
        nivel_busqueda, fuente_pequena
    ):
        sx = int(self.x - cam_x)
        sy = int(self.y - cam_y)

        tam = 86

        superficie = pygame.Surface(
            (tam, tam),
            pygame.SRCALPHA
        )

        cx = tam // 2
        cy = tam // 2

        pygame.draw.rect(
            superficie,
            (20, 24, 34, 140),
            (cx - 28, cy - 13, 58, 28),
            border_radius=7
        )

        pygame.draw.rect(
            superficie,
            (240, 244, 250),
            (cx - 29, cy - 14, 58, 28),
            border_radius=7
        )

        pygame.draw.rect(
            superficie,
            (25, 75, 165),
            (cx - 14, cy - 14, 28, 28)
        )

        pygame.draw.rect(
            superficie,
            (25, 32, 44),
            (cx - 10, cy - 11, 20, 22),
            border_radius=4
        )

        parpadeo = (
            pygame.time.get_ticks() // 140
        ) % 2 == 0

        color_izq = (
            (240, 45, 45)
            if nivel_busqueda > 0 and parpadeo
            else (120, 35, 35)
        )

        color_der = (
            (45, 130, 255)
            if nivel_busqueda > 0 and not parpadeo
            else (35, 65, 130)
        )

        pygame.draw.rect(
            superficie,
            color_izq,
            (cx - 2, cy - 9, 5, 8)
        )

        pygame.draw.rect(
            superficie,
            color_der,
            (cx - 2, cy + 1, 5, 8)
        )

        rotado = pygame.transform.rotate(
            superficie,
            -self.angulo
        )

        rect_rotado = rotado.get_rect(
            center=(sx, sy)
        )

        pantalla.blit(
            rotado,
            rect_rotado.topleft
        )

        etiqueta = fuente_pequena.render(
            "Policía Nacional",
            True,
            (155, 200, 255)
        )

        pantalla.blit(
            etiqueta,
            (sx - etiqueta.get_width() // 2, sy - 34)
        )


class SistemaNPCsYPolicia:

    def __init__(self):

        self.npcs = [
            NPC(
                "Cek",
                865,
                345,
                (195, 45, 45),
                gorra=True
            ),

            NPC(
                "Abrah",
                925,
                345,
                (45, 155, 95),
                gorra=True
            ),

            NPC(
                "Colmadero",
                605,
                1200,
                (220, 150, 45)
            ),

            NPC(
                "Vecino",
                640,
                1255,
                (75, 115, 175),
                ruta=[
                    (640, 1255),
                    (640, 1025),
                    (1070, 1025),
                    (1070, 1255),
                    (640, 1255)
                ],
                velocidad=1.3
            ),

            NPC(
                "Joven del Barrio",
                1070,
                405,
                (140, 85, 175),
                gorra=True,
                ruta=[
                    (1070, 405),
                    (1070, 605),
                    (640, 605),
                    (640, 405),
                    (1070, 405)
                ],
                velocidad=1.6
            )
        ]

        self.patrullas = [
            PatrullaPolicia(
                640,
                205,
                [
                    (640, 205),
                    (1785, 205),
                    (1785, 1255),
                    (640, 1255)
                ]
            ),

            PatrullaPolicia(
                1070,
                805,
                [
                    (1070, 805),
                    (1785, 805),
                    (1785, 405),
                    (1070, 405)
                ]
            )
        ]

        self.nivel_busqueda = 0
        self.tiempo_enfriamiento = 0

    def actualizar(self, mynor, estado_juego):

        ahora = pygame.time.get_ticks()

        # Actualizar habitantes y sus relaciones.
        for npc in self.npcs:
            otros = [
                otro for otro in self.npcs
                if otro is not npc
            ]

            npc.actualizar(
                mynor,
                otros,
                ahora
            )

        # Sistema policial.
        for patrulla in self.patrullas:

            distancia = math.hypot(
                patrulla.x - mynor.x,
                patrulla.y - mynor.y
            )

            if distancia < 240 and mynor.vehiculo is not None:

                infraccion = (
                    mynor.vehiculo.calibrando
                    or abs(mynor.vehiculo.velocidad) > 9.5
                )

                if infraccion and self.nivel_busqueda < 2:
                    self.nivel_busqueda = 2

                    estado_juego.notificar(
                        "¡La policía te vio calibrando! "
                        "Aléjate para perderlos"
                    )

                if infraccion:
                    self.tiempo_enfriamiento = ahora + 7000

            patrulla.actualizar(
                mynor,
                self.nivel_busqueda
            )

            distancia = math.hypot(
                patrulla.x - mynor.x,
                patrulla.y - mynor.y
            )

            if self.nivel_busqueda > 0 and distancia < 48:

                velocidad_actual = (
                    abs(mynor.vehiculo.velocidad)
                    if mynor.vehiculo
                    else 0.0
                )

                if velocidad_actual < 4.5:

                    multa = min(mynor.dinero, 300)
                    mynor.dinero -= multa

                    if mynor.vehiculo:
                        mynor.vehiculo.velocidad = 0.0
                        mynor.vehiculo.calibrando = False

                    self.nivel_busqueda = 0

                    estado_juego.notificar(
                        f"La policía te detuvo: multa de RD${multa}"
                    )

                    break

        if (
            self.nivel_busqueda > 0
            and ahora > self.tiempo_enfriamiento
        ):

            todas_lejos = all(
                math.hypot(
                    patrulla.x - mynor.x,
                    patrulla.y - mynor.y
                ) > 360
                for patrulla in self.patrullas
            )

            if todas_lejos:
                self.nivel_busqueda = 0

                estado_juego.notificar(
                    "Perdiste a la policía. Zona despejada"
                )

    def dibujar(
        self, pantalla, cam_x, cam_y, fuente_pequena
    ):

        for npc in self.npcs:
            npc.dibujar(
                pantalla,
                cam_x,
                cam_y,
                fuente_pequena
            )

        for patrulla in self.patrullas:
            patrulla.dibujar(
                pantalla,
                cam_x,
                cam_y,
                self.nivel_busqueda,
                fuente_pequena
            )

    def dibujar_hud_policia(
        self, pantalla, ancho_pantalla, fuente_pequena
    ):

        if self.nivel_busqueda <= 0:
            return

        caja_w = 235
        caja_x = ancho_pantalla - caja_w - 15
        caja_y = 60

        parpadeo = (
            pygame.time.get_ticks() // 180
        ) % 2 == 0

        borde = (
            (240, 55, 55)
            if parpadeo
            else (55, 135, 255)
        )

        pygame.draw.rect(
            pantalla,
            (20, 24, 34),
            (caja_x, caja_y, caja_w, 36),
            border_radius=8
        )

        pygame.draw.rect(
            pantalla,
            borde,
            (caja_x, caja_y, caja_w, 36),
            2,
            border_radius=8
        )

        estrellas = "★ " * self.nivel_busqueda

        texto = fuente_pequena.render(
            f"POLICÍA: {estrellas.strip()}",
            True,
            (255, 220, 90)
        )

        pantalla.blit(
            texto,
            (caja_x + 14, caja_y + 9)
        )


if __name__ == "__main__":
    sistema = SistemaNPCsYPolicia()
    print("Sistema de NPCs y Policía listo.")