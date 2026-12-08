import math
import pygame

class NPC:

    def __init__(self, nombre, x, y, color_ropa, gorra=False, ruta=None, velocidad=1.4):
        self.nombre = nombre
        self.x = float(x)
        self.y = float(y)
        self.color_ropa = color_ropa
        self.gorra = gorra
        self.ruta = ruta if ruta else [(x, y)]
        self.indice_punto = 0
        self.velocidad = velocidad

    def actualizar(self):
        if len(self.ruta) <= 1:
            return

        objetivo_x, objetivo_y = self.ruta[self.indice_punto]
        dx = objetivo_x - self.x
        dy = objetivo_y - self.y
        dist = math.hypot(dx, dy)

        if dist < 6:
            self.indice_punto = (self.indice_punto + 1) % len(self.ruta)
        else:
            self.x += (dx / dist) * self.velocidad
            self.y += (dy / dist) * self.velocidad

    def dibujar(self, pantalla, cam_x, cam_y, fuente_pequena):
        sx = int(self.x - cam_x)
        sy = int(self.y - cam_y)

        # Sombra
        pygame.draw.ellipse(pantalla, (25, 29, 40), (sx - 15, sy + 24, 30, 8))
        # Piernas
        pygame.draw.rect(pantalla, (35, 38, 46), (sx - 10, sy + 4, 8, 22), border_radius=3)
        pygame.draw.rect(pantalla, (35, 38, 46), (sx + 2, sy + 4, 8, 22), border_radius=3)
        # Torso
        pygame.draw.rect(pantalla, self.color_ropa, (sx - 12, sy - 20, 24, 26), border_radius=6)
        # Cabeza
        pygame.draw.circle(pantalla, (180, 132, 98), (sx, sy - 30), 9)
        if self.gorra:
            pygame.draw.arc(pantalla, (25, 25, 30), (sx - 10, sy - 41, 20, 14), 3.14, 6.28, 6)

        etiqueta = fuente_pequena.render(self.nombre, True, (235, 240, 248))
        pantalla.blit(etiqueta, (sx - etiqueta.get_width() // 2, sy - 56))


class PatrullaPolicia:

    def __init__(self, x, y, ruta):
        self.x = float(x)
        self.y = float(y)
        self.ruta = ruta
        self.indice_punto = 0
        self.angulo = 0.0
        self.velocidad_patrulla = 3.2
        self.velocidad_persecucion = 7.4

    def actualizar(self, mynor, nivel_busqueda):
        if nivel_busqueda > 0:
            objetivo_x, objetivo_y = mynor.x, mynor.y
            vel = self.velocidad_persecucion
        else:
            objetivo_x, objetivo_y = self.ruta[self.indice_punto]
            vel = self.velocidad_patrulla

        dx = objetivo_x - self.x
        dy = objetivo_y - self.y
        dist = math.hypot(dx, dy)

        if nivel_busqueda == 0 and dist < 25:
            self.indice_punto = (self.indice_punto + 1) % len(self.ruta)
        elif dist > 10:
            self.angulo = math.degrees(math.atan2(dy, dx))
            self.x += (dx / dist) * vel
            self.y += (dy / dist) * vel

    def dibujar(self, pantalla, cam_x, cam_y, nivel_busqueda, fuente_pequena):
        sx = int(self.x - cam_x)
        sy = int(self.y - cam_y)

        tam = 86
        superficie = pygame.Surface((tam, tam), pygame.SRCALPHA)
        cx, cy = tam // 2, tam // 2

        # Sombra y carrocería blanca/azul de patrulla
        pygame.draw.rect(superficie, (20, 24, 34, 140), (cx - 28, cy - 13, 58, 28), border_radius=7)
        pygame.draw.rect(superficie, (240, 244, 250), (cx - 29, cy - 14, 58, 28), border_radius=7)
        pygame.draw.rect(superficie, (25, 75, 165), (cx - 14, cy - 14, 28, 28))
        pygame.draw.rect(superficie, (25, 32, 44), (cx - 10, cy - 11, 20, 22), border_radius=4)

        # Sirenas azul y rojo (parpadean rápido si está persiguiendo)
        parpadeo = (pygame.time.get_ticks() // 140) % 2 == 0
        color_izq = (240, 45, 45) if (nivel_busqueda > 0 and parpadeo) else (120, 35, 35)
        color_der = (45, 130, 255) if (nivel_busqueda > 0 and not parpadeo) else (35, 65, 130)
        pygame.draw.rect(superficie, color_izq, (cx - 2, cy - 9, 5, 8))
        pygame.draw.rect(superficie, color_der, (cx - 2, cy + 1, 5, 8))

        rotado = pygame.transform.rotate(superficie, -self.angulo)
        rect_rotado = rotado.get_rect(center=(sx, sy))
        pantalla.blit(rotado, rect_rotado.topleft)

        lbl = fuente_pequena.render("Policía Nacional", True, (155, 200, 255))
        pantalla.blit(lbl, (sx - lbl.get_width() // 2, sy - 34))


class SistemaNPCsYPolicia:

    def __init__(self):
        # Personajes fijos y vecinos con rutinas en Sabana Perdida
        self.npcs = [
            NPC("Ceky", 865, 345, (195, 45, 45), gorra=True),
            NPC("Abrah", 925, 345, (45, 155, 95), gorra=True),
            NPC("Colmadero", 605, 1200, (220, 150, 45), gorra=False),
            NPC(
                "Vecino", 340, 1255, (75, 115, 175),
                ruta=[(340, 1255), (580, 1255), (580, 1025), (340, 1025)],
                velocidad=1.3
            ),
            NPC(
                "Joven del Barrio", 750, 405, (140, 85, 175), gorra=True,
                ruta=[(750, 405), (1050, 405), (1050, 605), (750, 605)],
                velocidad=1.6
            ),
        ]

        # Patrullas circulando por las avenidas principales
        self.patrullas = [
            PatrullaPolicia(
                640, 205,
                [(640, 205), (1785, 205), (1785, 1255), (640, 1255)]
            ),
            PatrullaPolicia(
                1070, 805,
                [(1070, 805), (1785, 805), (1785, 405), (1070, 405)]
            )
        ]

        self.nivel_busqueda = 0       # 0 a 3 estrellas
        self.tiempo_enfriamiento = 0

    def actualizar(self, mynor, estado_juego):
        for npc in self.npcs:
            npc.actualizar()

        ahora = pygame.time.get_ticks()

        for patrulla in self.patrullas:
            dist = math.hypot(patrulla.x - mynor.x, patrulla.y - mynor.y)

            # Detectar infracciones frente a una patrulla (calibrando o exceso de velocidad)
            if dist < 240 and mynor.vehiculo is not None:
                if mynor.vehiculo.calibrando or abs(mynor.vehiculo.velocidad) > 9.5:
                    if self.nivel_busqueda < 2:
                        self.nivel_busqueda = 2
                        estado_juego.notificar("¡La policía te vio calibrando! Aléjate para perderlos")
                    self.tiempo_enfriamiento = ahora + 7000

            patrulla.actualizar(mynor, self.nivel_busqueda)

            # Consecuencia si la patrulla te alcanza mientras te busca
            if self.nivel_busqueda > 0 and dist < 48:
                vel_actual = abs(mynor.vehiculo.velocidad) if mynor.vehiculo else 0.0
                if vel_actual < 4.5:
                    multa = min(mynor.dinero, 300)
                    mynor.dinero -= multa
                    if mynor.vehiculo:
                        mynor.vehiculo.velocidad = 0.0
                        mynor.vehiculo.calibrando = False
                    self.nivel_busqueda = 0
                    estado_juego.notificar(f"La policía te detuvo: multa de RD${multa}")
                    break

        # Bajar nivel de búsqueda si logras escapar y enfriar la zona
        if self.nivel_busqueda > 0 and ahora > self.tiempo_enfriamiento:
            todas_lejos = all(
                math.hypot(p.x - mynor.x, p.y - mynor.y) > 360
                for p in self.patrullas
            )
            if todas_lejos:
                self.nivel_busqueda = 0
                estado_juego.notificar("Perdiste a la policía. Zona despejada")

    def dibujar(self, pantalla, cam_x, cam_y, fuente_pequena):
        for npc in self.npcs:
            npc.dibujar(pantalla, cam_x, cam_y, fuente_pequena)

        for patrulla in self.patrullas:
            patrulla.dibujar(pantalla, cam_x, cam_y, self.nivel_busqueda, fuente_pequena)

    def dibujar_hud_policia(self, pantalla, ancho_pantalla, fuente_pequena):
        if self.nivel_busqueda <= 0:
            return

        caja_w = 235
        caja_x = ancho_pantalla - caja_w - 15
        caja_y = 60

        parpadeo = (pygame.time.get_ticks() // 180) % 2 == 0
        borde = (240, 55, 55) if parpadeo else (55, 135, 255)

        pygame.draw.rect(pantalla, (20, 24, 34), (caja_x, caja_y, caja_w, 36), border_radius=8)
        pygame.draw.rect(pantalla, borde, (caja_x, caja_y, caja_w, 36), 2, border_radius=8)

        estrellas = "★ " * self.nivel_busqueda
        txt = fuente_pequena.render(f"POLICÍA: {estrellas.strip()}", True, (255, 220, 90))
        pantalla.blit(txt, (caja_x + 14, caja_y + 9))

if __name__ == "__main__":
    sistema = SistemaNPCsYPolicia()
    print("Sistema de NPCs y Policía listo.")