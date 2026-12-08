import math
import pygame


class Vehiculo:

    def __init__(self, marca, modelo, tipo, x=0, y=0, color=(200, 45, 45), angulo=0.0):
        self.marca = marca
        self.modelo = modelo
        self.tipo = tipo  # "Automóvil" o "Motor"
        self.x = float(x)
        self.y = float(y)
        self.color = color
        self.angulo = float(angulo)
        self.velocidad = 0.0
        self.conductor = None
        self.calibrando = False

        if self.tipo.lower() == "motor":
            self.largo = 36
            self.ancho = 14
            self.vel_max = 11.4
            self.vel_reversa = -2.5
            self.aceleracion = 0.42
            self.friccion = 0.08
            self.giro = 4.9
        else:
            self.largo = 58
            self.ancho = 28
            self.vel_max = 12.2
            self.vel_reversa = -4.2
            self.aceleracion = 0.26
            self.friccion = 0.06
            self.giro = 3.2

    def mostrar_informacion(self):
        print("Marca:", self.marca)
        print("Modelo:", self.modelo)
        print("Tipo:", self.tipo)

    def nombre_completo(self):
        return f"{self.marca} {self.modelo}"

    def obtener_hitbox(self, x=None, y=None):
        vx = self.x if x is None else x
        vy = self.y if y is None else y
        radio = int(max(self.largo, self.ancho) * 0.42)
        return pygame.Rect(int(vx - radio), int(vy - radio), radio * 2, radio * 2)

    def esta_cerca(self, x, y, distancia_max=65):
        return math.hypot(self.x - x, self.y - y) <= distancia_max

    def actualizar(self, teclas, mundo):
        if self.conductor is not None:
            acelerando = teclas[pygame.K_UP] or teclas[pygame.K_w]
            frenando_reversa = teclas[pygame.K_DOWN] or teclas[pygame.K_s]
            girando_izq = teclas[pygame.K_LEFT] or teclas[pygame.K_a]
            girando_der = teclas[pygame.K_RIGHT] or teclas[pygame.K_d]
            freno_mano = teclas[pygame.K_SPACE]

            # Calibrar en motor dejando pisada la C mientras aceleras
            if self.tipo.lower() == "motor" and teclas[pygame.K_c] and self.velocidad > 3.5 and acelerando:
                self.calibrando = True
            else:
                self.calibrando = False

            vel_tope = self.vel_max * (1.15 if self.calibrando else 1.0)

            if acelerando:
                self.velocidad = min(vel_tope, self.velocidad + self.aceleracion)
            elif frenando_reversa:
                if self.velocidad > 0.3:
                    self.velocidad -= self.aceleracion * 1.6
                else:
                    self.velocidad = max(self.vel_reversa, self.velocidad - self.aceleracion * 0.8)
            else:
                if abs(self.velocidad) <= self.friccion:
                    self.velocidad = 0.0
                elif self.velocidad > 0:
                    self.velocidad -= self.friccion
                else:
                    self.velocidad += self.friccion

            if freno_mano:
                self.calibrando = False
                self.velocidad *= 0.85
                if abs(self.velocidad) < 0.2:
                    self.velocidad = 0.0

            if abs(self.velocidad) > 0.25:
                direccion_giro = 1 if self.velocidad >= 0 else -1
                factor_giro = min(1.0, abs(self.velocidad) / 4.0)
                giro_actual = self.giro * (0.65 if self.calibrando else 1.0)
                if girando_izq:
                    self.angulo -= giro_actual * factor_giro * direccion_giro
                if girando_der:
                    self.angulo += giro_actual * factor_giro * direccion_giro
        else:
            self.calibrando = False
            if abs(self.velocidad) <= self.friccion:
                self.velocidad = 0.0
            elif self.velocidad > 0:
                self.velocidad -= self.friccion
            else:
                self.velocidad += self.friccion

        rad = math.radians(self.angulo)
        dx = math.cos(rad) * self.velocidad
        dy = math.sin(rad) * self.velocidad

        nueva_x = max(35, min(mundo.ancho - 35, self.x + dx))
        if not any(self.obtener_hitbox(nueva_x, self.y).colliderect(ed) for ed in mundo.edificios):
            self.x = nueva_x
        else:
            self.velocidad *= -0.25
            self.calibrando = False

        nueva_y = max(35, min(mundo.alto - 35, self.y + dy))
        if not any(self.obtener_hitbox(self.x, nueva_y).colliderect(ed) for ed in mundo.edificios):
            self.y = nueva_y
        else:
            self.velocidad *= -0.25
            self.calibrando = False

        if self.conductor is not None:
            self.conductor.x = self.x
            self.conductor.y = self.y

    def dibujar(self, pantalla, cam_x, cam_y, fuente_pequena):
        sx = int(self.x - cam_x)
        sy = int(self.y - cam_y)

        tam = max(self.largo, self.ancho) + 28
        superficie = pygame.Surface((tam, tam), pygame.SRCALPHA)
        cx, cy = tam // 2, tam // 2

        if self.tipo.lower() == "motor":
            if self.calibrando:
                pygame.draw.ellipse(superficie, (20, 24, 34, 140), (cx - 18, cy - 6, 26, 12))
                pygame.draw.circle(superficie, (255, 200, 40), (cx - 21, cy - 2), 3)
                pygame.draw.circle(superficie, (255, 110, 20), (cx - 24, cy + 2), 2)
                pygame.draw.rect(superficie, (20, 20, 22), (cx - 18, cy - 3, 10, 6), border_radius=2)
                pygame.draw.rect(superficie, self.color, (cx - 12, cy - 6, 20, 12), border_radius=4)
                pygame.draw.ellipse(superficie, (20, 20, 22), (cx + 7, cy - 5, 12, 10))
                pygame.draw.ellipse(superficie, (120, 120, 130), (cx + 10, cy - 2, 6, 4))
                pygame.draw.line(superficie, (210, 210, 215), (cx + 4, cy - 10), (cx + 4, cy + 10), 3)
                pygame.draw.circle(superficie, (255, 245, 180), (cx + 13, cy), 4)
            else:
                pygame.draw.ellipse(superficie, (20, 24, 34, 140), (cx - 18, cy - 6, 36, 12))
                pygame.draw.rect(superficie, (20, 20, 22), (cx - 18, cy - 3, 10, 6), border_radius=2)
                pygame.draw.rect(superficie, (20, 20, 22), (cx + 8, cy - 3, 10, 6), border_radius=2)
                pygame.draw.rect(superficie, self.color, (cx - 11, cy - 5, 22, 10), border_radius=4)
                pygame.draw.rect(superficie, (30, 30, 35), (cx - 10, cy - 4, 11, 8), border_radius=2)
                pygame.draw.line(superficie, (210, 210, 215), (cx + 6, cy - 9), (cx + 6, cy + 9), 3)
                pygame.draw.circle(superficie, (255, 245, 180), (cx + 15, cy), 3)
        else:
            pygame.draw.rect(superficie, (20, 24, 34, 140), (cx - 28, cy - 13, 58, 28), border_radius=7)
            pygame.draw.rect(superficie, self.color, (cx - 29, cy - 14, 58, 28), border_radius=7)
            pygame.draw.rect(superficie, (30, 36, 48), (cx - 14, cy - 11, 28, 22), border_radius=4)
            pygame.draw.rect(superficie, self.color, (cx - 8, cy - 10, 14, 20), border_radius=3)
            pygame.draw.rect(superficie, (255, 245, 180), (cx + 26, cy - 11, 3, 6))
            pygame.draw.rect(superficie, (255, 245, 180), (cx + 26, cy + 5, 3, 6))
            pygame.draw.rect(superficie, (235, 50, 50), (cx - 29, cy - 11, 3, 6))
            pygame.draw.rect(superficie, (235, 50, 50), (cx - 29, cy + 5, 3, 6))

        if self.conductor is not None:
            pygame.draw.circle(superficie, (25, 25, 30), (cx - 1, cy), 6)

        rotado = pygame.transform.rotate(superficie, -self.angulo)
        rect_rotado = rotado.get_rect(center=(sx, sy))
        pantalla.blit(rotado, rect_rotado.topleft)

        etiqueta = fuente_pequena.render(self.nombre_completo(), True, (245, 245, 245))
        pantalla.blit(etiqueta, (sx - etiqueta.get_width() // 2, sy - 34))


if __name__ == "__main__":
    accord = Vehiculo(
        "Honda",
        "Accord 2.0",
        "Automóvil"
    )

    print("=== VEHÍCULOS MGFIVE ===")
    accord.mostrar_informacion()