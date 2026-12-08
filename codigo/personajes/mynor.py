import math
import pygame


class PersonajePrincipal:

    def __init__(self, x=640, y=405):
        self.nombre = "Mynor"
        self.rol = "Protagonista"
        self.ubicacion = "Sabana Perdida"
        self.dinero = 0
        self.vehiculo = None

        # Posición en el mundo
        self.x = float(x)
        self.y = float(y)

        # Velocidades de movimiento
        self.vel_caminar = 3.8
        self.vel_correr = 6.8
        self.corriendo = False

        # Sistema de salto (altura z sobre el suelo)
        self.z = 0.0
        self.vel_z = 0.0
        self.gravedad = 0.65
        self.fuerza_salto = 11.5
        self.en_aire = False

    def mostrar_personaje(self):
        print("=== PERSONAJE PRINCIPAL ===")
        print("Nombre:", self.nombre)
        print("Rol:", self.rol)
        print("Ubicación:", self.ubicacion)
        print("Dinero:", self.dinero)
        print("Vehículo:", self.vehiculo)

    def obtener_hitbox(self, x=None, y=None):
        px = self.x if x is None else x
        py = self.y if y is None else y
        # Caja de colisión en los pies de Mynor
        return pygame.Rect(int(px - 14), int(py + 12), 28, 18)

    def saltar(self):
        if not self.en_aire:
            self.vel_z = self.fuerza_salto
            self.en_aire = True

    def actualizar(self, teclas, mundo):
        dx = 0.0
        dy = 0.0

        if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
            dx -= 1
        if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
            dx += 1
        if teclas[pygame.K_UP] or teclas[pygame.K_w]:
            dy -= 1
        if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:
            dy += 1

        # Normalizar movimiento diagonal para no ir más rápido en diagonal
        if dx != 0 and dy != 0:
            factor = 1 / math.sqrt(2)
            dx *= factor
            dy *= factor

        # Correr con Shift izquierdo o derecho
        self.corriendo = bool(
            (teclas[pygame.K_LSHIFT] or teclas[pygame.K_RSHIFT]) and (dx != 0 or dy != 0)
        )
        velocidad_actual = self.vel_correr if self.corriendo else self.vel_caminar

        # Movimiento y colisión en eje X
        nueva_x = max(25, min(mundo.ancho - 25, self.x + dx * velocidad_actual))
        hitbox_x = self.obtener_hitbox(nueva_x, self.y)
        if not any(hitbox_x.colliderect(ed) for ed in mundo.edificios):
            self.x = nueva_x

        # Movimiento y colisión en eje Y
        nueva_y = max(55, min(mundo.alto - 40, self.y + dy * velocidad_actual))
        hitbox_y = self.obtener_hitbox(self.x, nueva_y)
        if not any(hitbox_y.colliderect(ed) for ed in mundo.edificios):
            self.y = nueva_y

        # Física del salto
        if self.en_aire:
            self.z += self.vel_z
            self.vel_z -= self.gravedad
            if self.z <= 0:
                self.z = 0.0
                self.vel_z = 0.0
                self.en_aire = False

    def estado_movimiento(self):
        if self.en_aire:
            return "Saltando"
        if self.corriendo:
            return "Corriendo"
        return "Caminando"

    def dibujar(self, pantalla, cam_x, cam_y, fuente_pequena):
        x = int(self.x - cam_x)
        suelo_y = int(self.y - cam_y)
        y = int(suelo_y - self.z)  # Elevación visual al saltar

        piel = (190, 145, 110)
        cabello = (30, 22, 18)
        gorra = (25, 25, 30)
        sudadera = (30, 48, 105)
        sudadera_sombra = (20, 34, 75)
        pantalon = (38, 39, 48)
        pantalon_sombra = (25, 26, 33)
        tenis = (225, 225, 220)
        suela = (35, 35, 35)
        blanco = (245, 245, 245)

        # Sombra en el suelo (se achica ligeramente al saltar)
        encogimiento = int(self.z * 0.15)
        ancho_sombra = max(18, 38 - encogimiento)
        alto_sombra = max(5, 9 - encogimiento // 2)
        pygame.draw.ellipse(
            pantalla, (25, 29, 40),
            (x - ancho_sombra // 2, suelo_y + 27, ancho_sombra, alto_sombra)
        )

        # Piernas del pantalón holgado
        pygame.draw.polygon(
            pantalla, pantalon,
            [(x - 11, y + 3), (x - 1, y + 5), (x - 5, y + 27), (x - 17, y + 27)]
        )
        pygame.draw.polygon(
            pantalla, pantalon,
            [(x + 1, y + 5), (x + 11, y + 3), (x + 17, y + 27), (x + 5, y + 27)]
        )
        pygame.draw.line(pantalla, pantalon_sombra, (x, y + 8), (x, y + 20), 2)

        # Tenis
        pygame.draw.ellipse(pantalla, suela, (x - 21, y + 24, 19, 10))
        pygame.draw.ellipse(pantalla, tenis, (x - 20, y + 22, 18, 9))
        pygame.draw.ellipse(pantalla, suela, (x + 2, y + 24, 19, 10))
        pygame.draw.ellipse(pantalla, tenis, (x + 3, y + 22, 18, 9))

        # Brazos y mangas
        pygame.draw.line(pantalla, sudadera_sombra, (x - 10, y - 17), (x - 19, y + 1), 11)
        pygame.draw.line(pantalla, sudadera_sombra, (x + 10, y - 17), (x + 19, y + 1), 11)

        # Manos
        pygame.draw.circle(pantalla, piel, (x - 19, y + 4), 5)
        pygame.draw.circle(pantalla, piel, (x + 19, y + 4), 5)

        # Sudadera ancha
        pygame.draw.polygon(
            pantalla, sudadera,
            [
                (x - 10, y - 23), (x + 10, y - 23),
                (x + 15, y - 4), (x + 12, y + 10),
                (x - 12, y + 10), (x - 15, y - 4)
            ]
        )
        pygame.draw.line(pantalla, sudadera_sombra, (x - 9, y + 3), (x + 9, y + 3), 2)

        # Cordones de la capucha
        pygame.draw.line(pantalla, blanco, (x - 3, y - 17), (x - 4, y - 7), 1)
        pygame.draw.line(pantalla, blanco, (x + 3, y - 17), (x + 4, y - 7), 1)

        # Cuello y cabeza
        pygame.draw.rect(pantalla, piel, (x - 5, y - 29, 10, 9))
        pygame.draw.ellipse(pantalla, piel, (x - 10, y - 45, 20, 22))
        pygame.draw.circle(pantalla, piel, (x - 10, y - 34), 3)
        pygame.draw.circle(pantalla, piel, (x + 10, y - 34), 3)

        # Gorra urbana
        pygame.draw.arc(pantalla, gorra, (x - 11, y - 49, 22, 17), 3.14, 6.28, 7)
        pygame.draw.line(pantalla, gorra, (x - 10, y - 42), (x + 13, y - 42), 5)
        pygame.draw.line(pantalla, gorra, (x + 3, y - 42), (x + 15, y - 40), 3)

        # Ojos
        pygame.draw.circle(pantalla, cabello, (x - 4, y - 34), 1)
        pygame.draw.circle(pantalla, cabello, (x + 4, y - 34), 1)

        # Etiqueta
        etiqueta = fuente_pequena.render(self.nombre, True, blanco)
        pantalla.blit(etiqueta, (x + 23, y - 43))


if __name__ == "__main__":
    personaje = PersonajePrincipal()
    personaje.mostrar_personaje()