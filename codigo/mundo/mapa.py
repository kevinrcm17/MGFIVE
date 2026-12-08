import pygame


class MundoMGFIVE:

    def __init__(self):
        self.pais = "República Dominicana"
        self.zona_inicial = "Sabana Perdida"
        self.lugares = [
            "Sabana Perdida",
            "Los Mina",
            "Villa Mella",
            "Piantini",
            "Zona Colonial",
            "Malecón",
            "Boca Chica",
            "San Juan"
        ]

        # Dimensiones del prototipo de Sabana Perdida (más grande que la pantalla para probar cámara)
        self.ancho = 2200
        self.alto = 1600

        # Colores del entorno
        self.color_fondo = (39, 47, 65)
        self.color_calle = (112, 123, 143)
        self.color_edificio = (57, 65, 82)
        self.color_borde = (85, 96, 115)
        self.color_rojo = (190, 45, 45)
        self.color_blanco = (245, 245, 245)

        # Edificios con colisión (x, y, ancho, alto)
        self.edificios = [
            pygame.Rect(40, 40, 240, 120), pygame.Rect(320, 40, 220, 120),
            pygame.Rect(740, 40, 260, 120), pygame.Rect(1140, 40, 280, 120),
            pygame.Rect(1460, 40, 300, 120), pygame.Rect(1800, 40, 340, 120),

            pygame.Rect(40, 250, 220, 110), pygame.Rect(300, 250, 240, 110),
            pygame.Rect(740, 250, 260, 110), pygame.Rect(1140, 250, 280, 110),
            pygame.Rect(1460, 250, 300, 110), pygame.Rect(1800, 250, 340, 110),

            pygame.Rect(40, 450, 240, 110), pygame.Rect(320, 450, 220, 110),
            pygame.Rect(740, 450, 260, 110), pygame.Rect(1140, 450, 280, 110),
            pygame.Rect(1460, 450, 300, 110), pygame.Rect(1800, 450, 340, 110),

            pygame.Rect(40, 650, 240, 110), pygame.Rect(320, 650, 220, 110),
            pygame.Rect(740, 650, 260, 110), pygame.Rect(1140, 650, 280, 110),
            pygame.Rect(1460, 650, 300, 110), pygame.Rect(1800, 650, 340, 110),

            pygame.Rect(40, 860, 240, 120), pygame.Rect(320, 860, 220, 120),
            pygame.Rect(740, 860, 260, 120), pygame.Rect(1140, 860, 280, 120),
            pygame.Rect(1460, 860, 300, 120), pygame.Rect(1800, 860, 340, 120),

            pygame.Rect(40, 1080, 240, 130), pygame.Rect(320, 1080, 220, 130),
            pygame.Rect(740, 1080, 260, 130), pygame.Rect(1140, 1080, 280, 130),
            pygame.Rect(1460, 1080, 300, 130), pygame.Rect(1800, 1080, 340, 130),

            pygame.Rect(40, 1310, 240, 220), pygame.Rect(320, 1310, 220, 220),
            pygame.Rect(740, 1310, 260, 220), pygame.Rect(1140, 1310, 280, 220),
            pygame.Rect(1460, 1310, 300, 220), pygame.Rect(1800, 1310, 340, 220),
        ]

        self.calles_horizontales = [
            (185, "HERMANAS MIRABAL"),
            (385, "ANACAONA"),
            (585, "PROGRESO"),
            (785, "MA. T. SANCHEZ"),
            (1005, "CALLE 30"),
            (1235, "CALLE 28"),
            (1545, "RP. 24")
        ]

        self.calles_verticales = [
            (620, "R. M. MELLA"),
            (1050, "STGO. DUARTE"),
            (1765, "AV. LOS RESTAURADORES")
        ]

        self.bloque_coro = pygame.Rect(810, 265, 175, 65)

    def mostrar_mundo(self):
        print("=== MUNDO DE MGFIVE ===")
        print(f"País: {self.pais}")
        print(f"Zona inicial: {self.zona_inicial}")
        print("Lugares del mapa:")

        for lugar in self.lugares:
            print("-", lugar)

    def dibujar(self, pantalla, cam_x, cam_y, fuente_pequena):
        pantalla.fill(self.color_fondo)

        # Calles horizontales
        for cy, nombre in self.calles_horizontales:
            rect_calle = pygame.Rect(-cam_x, cy - cam_y, self.ancho, 42)
            pygame.draw.rect(pantalla, self.color_calle, rect_calle)
            etiqueta = fuente_pequena.render(nombre, True, self.color_blanco)
            pantalla.blit(etiqueta, (int(45 - cam_x), int(cy + 12 - cam_y)))

        # Calles verticales
        for cx, nombre in self.calles_verticales:
            rect_calle = pygame.Rect(cx - cam_x, -cam_y, 42, self.alto)
            pygame.draw.rect(pantalla, self.color_calle, rect_calle)
            etiqueta = fuente_pequena.render(nombre, True, self.color_blanco)
            pantalla.blit(etiqueta, (int(cx + 48 - cam_x), int(35 - cam_y)))

        # Edificios
        for edificio in self.edificios:
            rect_pantalla = pygame.Rect(
                edificio.x - cam_x, edificio.y - cam_y,
                edificio.width, edificio.height
            )
            pygame.draw.rect(pantalla, self.color_edificio, rect_pantalla)
            pygame.draw.rect(pantalla, self.color_borde, rect_pantalla, 2)

        # Marcador provisional del Bloque del Coro en el prototipo 2D.
        # La posición definitiva debe ajustarse usando la captura de mapa marcada por el creador.
        # Estas coordenadas de prueba no sustituyen esa referencia geográfica.
        bloque_pantalla = pygame.Rect(
            self.bloque_coro.x - cam_x, self.bloque_coro.y - cam_y,
            self.bloque_coro.width, self.bloque_coro.height
        )
        pygame.draw.rect(pantalla, self.color_rojo, bloque_pantalla)
        pygame.draw.rect(pantalla, self.color_blanco, bloque_pantalla, 3)

        t1 = fuente_pequena.render("BLOQUE DEL CORO", True, self.color_blanco)
        t2 = fuente_pequena.render("Mynor - Ceky - Abrah", True, self.color_blanco)
        pantalla.blit(t1, (bloque_pantalla.x + 8, bloque_pantalla.y + 10))
        pantalla.blit(t2, (bloque_pantalla.x + 8, bloque_pantalla.y + 34))


if __name__ == "__main__":
    mundo = MundoMGFIVE()
    mundo.mostrar_mundo()