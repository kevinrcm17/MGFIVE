import pygame


class SistemaDialogos:

    def __init__(self):
        self.activo = False
        self.lineas = []
        self.indice = 0
        self.al_terminar = None

    def iniciar(self, lineas, al_terminar=None):
        if not lineas:
            return
        self.lineas = lineas
        self.indice = 0
        self.activo = True
        self.al_terminar = al_terminar

    def avanzar(self):
        if not self.activo:
            return
        self.indice += 1
        if self.indice >= len(self.lineas):
            self.activo = False
            self.lineas = []
            self.indice = 0
            if self.al_terminar is not None:
                callback = self.al_terminar
                self.al_terminar = None
                callback()

    def _dibujar_texto_envuelto(self, pantalla, texto, x, y, ancho_max, fuente, color):
        palabras = texto.split(" ")
        linea = ""
        offset_y = 0
        for palabra in palabras:
            prueba = f"{linea} {palabra}".strip()
            if fuente.size(prueba)[0] <= ancho_max:
                linea = prueba
            else:
                img = fuente.render(linea, True, color)
                pantalla.blit(img, (x, y + offset_y))
                offset_y += fuente.get_height() + 4
                linea = palabra
        if linea:
            img = fuente.render(linea, True, color)
            pantalla.blit(img, (x, y + offset_y))

    def dibujar(self, pantalla, ancho_pantalla, alto_pantalla, fuente, fuente_pequena):
        if not self.activo or not self.lineas:
            return

        hablante, mensaje = self.lineas[self.indice]

        caja_w = ancho_pantalla - 140
        caja_h = 135
        caja_x = 70
        caja_y = alto_pantalla - caja_h - 55

        pygame.draw.rect(pantalla, (16, 20, 30), (caja_x, caja_y, caja_w, caja_h), border_radius=12)
        pygame.draw.rect(pantalla, (255, 205, 70), (caja_x, caja_y, caja_w, caja_h), 2, border_radius=12)

        colores_hablante = {
            "Mynor": (70, 145, 245),
            "Ceky": (220, 65, 65),
            "Abrah": (65, 185, 120),
            "Kim": (215, 95, 175),
        }
        color_tag = colores_hablante.get(hablante, (95, 110, 140))
        tag_w = fuente.size(hablante)[0] + 28
        pygame.draw.rect(pantalla, color_tag, (caja_x + 18, caja_y - 16, tag_w, 30), border_radius=8)
        nom_img = fuente.render(hablante, True, (245, 245, 245))
        pantalla.blit(nom_img, (caja_x + 32, caja_y - 12))

        self._dibujar_texto_envuelto(
            pantalla, mensaje,
            caja_x + 24, caja_y + 24, caja_w - 48,
            fuente, (242, 245, 250)
        )

        es_ultima = (self.indice == len(self.lineas) - 1)
        pie_txt = "[ENTER] Terminar" if es_ultima else f"[ENTER] Continuar ({self.indice + 1}/{len(self.lineas)})"
        pie_img = fuente_pequena.render(pie_txt, True, (255, 220, 90))
        pantalla.blit(pie_img, (caja_x + caja_w - pie_img.get_width() - 20, caja_y + caja_h - 28))


if __name__ == "__main__":
    dialogos = SistemaDialogos()
    print("Sistema de diálogos listo.")