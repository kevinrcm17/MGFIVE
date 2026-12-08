import pygame


class SistemaTelefono:

    def __init__(self):
        self.abierto = False
        self.pestana = "contactos"  # "contactos" o "mensajes"
        self.indice_seleccion = 0
        self.notificacion_pendiente = True

        # Estado de llamada
        self.llamada_activa = False
        self.llamada_entrante = False
        self.contacto_llamada = ""
        self.dialogo_llamada = ""

        # Contactos principales de MGFIVE
        self.contactos = [
            {
                "nombre": "Ceky",
                "estado": "En Sabana Perdida",
                "respuesta": "Klk Mynor, estamos aquí en el Bloque del Coro con Abrah. Caile cuando puedas."
            },
            {
                "nombre": "Abrah",
                "estado": "Activa",
                "respuesta": "Dime a ver Mynor, ¿ya sacaste el 115 o vas en el Accord?"
            },
            {
                "nombre": "Kim",
                "estado": "En línea",
                "respuesta": "Hola Mynor, avísame cuando te desocupes para vernos un rato."
            }
        ]

        # Bandeja de mensajes iniciales
        self.mensajes = [
            {
                "remitente": "Ceky",
                "texto": "Manito, arranca pal Bloque del Coro en la Anacaona que tenemos vuelta.",
                "leido": False
            },
            {
                "remitente": "Kim",
                "texto": "¿Dónde andas metido hoy? Ten cuidado en la calle.",
                "leido": False
            },
            {
                "remitente": "Abrah",
                "texto": "Llegué al bloque hace un rato, Ceky te está esperando.",
                "leido": True
            }
        ]

    def alternar(self):
        if self.llamada_entrante:
            self.llamada_entrante = False
            self.llamada_activa = True
            self.abierto = True
            return

        self.abierto = not self.abierto
        if self.abierto:
            self.notificacion_pendiente = False

    def recibir_llamada(self, nombre_contacto, mensaje_voz):
        self.abierto = True
        self.llamada_entrante = True
        self.llamada_activa = False
        self.contacto_llamada = nombre_contacto
        self.dialogo_llamada = mensaje_voz

    def recibir_mensaje(self, remitente, texto):
        self.mensajes.insert(0, {
            "remitente": remitente,
            "texto": texto,
            "leido": False
        })
        if not self.abierto:
            self.notificacion_pendiente = True

    def manejar_tecla(self, tecla):
        if not self.abierto:
            return

        # Si hay llamada entrante o activa
        if self.llamada_entrante:
            if tecla == pygame.K_RETURN:
                self.llamada_entrante = False
                self.llamada_activa = True
            elif tecla == pygame.K_BACKSPACE or tecla == pygame.K_ESCAPE:
                self.llamada_entrante = False
                self.llamada_activa = False
            return

        if self.llamada_activa:
            if tecla in (pygame.K_RETURN, pygame.K_BACKSPACE, pygame.K_ESCAPE):
                self.llamada_activa = False
            return

        # Cambiar entre Contactos y Mensajes con TAB
        if tecla == pygame.K_TAB:
            self.pestana = "mensajes" if self.pestana == "contactos" else "contactos"
            self.indice_seleccion = 0
            return

        lista_actual = self.contactos if self.pestana == "contactos" else self.mensajes
        if not lista_actual:
            return

        if tecla == pygame.K_UP:
            self.indice_seleccion = (self.indice_seleccion - 1) % len(lista_actual)
        elif tecla == pygame.K_DOWN:
            self.indice_seleccion = (self.indice_seleccion + 1) % len(lista_actual)
        elif tecla == pygame.K_RETURN:
            if self.pestana == "contactos":
                contacto = self.contactos[self.indice_seleccion]
                self.llamada_activa = True
                self.contacto_llamada = contacto["nombre"]
                self.dialogo_llamada = contacto["respuesta"]
            else:
                self.mensajes[self.indice_seleccion]["leido"] = True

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
                offset_y += fuente.get_height() + 3
                linea = palabra
        if linea:
            img = fuente.render(linea, True, color)
            pantalla.blit(img, (x, y + offset_y))

    def dibujar(self, pantalla, ancho_pantalla, alto_pantalla, fuente, fuente_pequena):
        # Si está cerrado, mostrar indicador discreto arriba a la derecha
        if not self.abierto:
            caja_x = ancho_pantalla - 235
            caja_y = 14
            pygame.draw.rect(pantalla, (20, 24, 34), (caja_x, caja_y, 220, 38), border_radius=8)
            no_leidos = sum(1 for m in self.mensajes if not m["leido"])
            if no_leidos > 0 or self.notificacion_pendiente:
                pygame.draw.circle(pantalla, (235, 65, 65), (caja_x + 16, caja_y + 19), 6)
                aviso = f"Teléfono (T) • {no_leidos} nuevo(s)"
                color_txt = (255, 220, 90)
            else:
                aviso = "Abrir Teléfono: [T]"
                color_txt = (220, 225, 235)
            img = fuente_pequena.render(aviso, True, color_txt)
            pantalla.blit(img, (caja_x + 30, caja_y + 11))
            return

        # Marco del teléfono abierto en la esquina inferior derecha
        tel_w = 290
        tel_h = 440
        tel_x = ancho_pantalla - tel_w - 20
        tel_y = alto_pantalla - tel_h - 55

        # Carcasa externa y pantalla
        pygame.draw.rect(pantalla, (18, 20, 26), (tel_x - 6, tel_y - 6, tel_w + 12, tel_h + 12), border_radius=22)
        pygame.draw.rect(pantalla, (30, 36, 48), (tel_x, tel_y, tel_w, tel_h), border_radius=18)

        # Barra superior del celular
        pygame.draw.rect(pantalla, (20, 25, 35), (tel_x, tel_y, tel_w, 34), border_top_left_radius=18, border_top_right_radius=18)
        hora = fuente_pequena.render("Claro RD  4G", True, (200, 210, 225))
        pantalla.blit(hora, (tel_x + 14, tel_y + 9))
        cerrar = fuente_pequena.render("[T] Cerrar", True, (255, 220, 90))
        pantalla.blit(cerrar, (tel_x + tel_w - cerrar.get_width() - 14, tel_y + 9))

        # Pantalla de llamada entrante o en curso
        if self.llamada_entrante or self.llamada_activa:
            estado = "LLAMADA ENTRANTE..." if self.llamada_entrante else "EN LLAMADA"
            color_est = (255, 210, 70) if self.llamada_entrante else (80, 220, 130)
            est_img = fuente_pequena.render(estado, True, color_est)
            pantalla.blit(est_img, (tel_x + tel_w // 2 - est_img.get_width() // 2, tel_y + 60))

            # Avatar circular del contacto
            pygame.draw.circle(pantalla, (55, 70, 105), (tel_x + tel_w // 2, tel_y + 130), 34)
            inicial = fuente.render(self.contacto_llamada[:1], True, (245, 245, 245))
            pantalla.blit(inicial, (tel_x + tel_w // 2 - inicial.get_width() // 2, tel_y + 120))

            nom_img = fuente.render(self.contacto_llamada, True, (245, 245, 245))
            pantalla.blit(nom_img, (tel_x + tel_w // 2 - nom_img.get_width() // 2, tel_y + 175))

            if self.llamada_activa:
                pygame.draw.rect(pantalla, (22, 27, 38), (tel_x + 16, tel_y + 215, tel_w - 32, 125), border_radius=10)
                self._dibujar_texto_envuelto(
                    pantalla, f'"{self.dialogo_llamada}"',
                    tel_x + 24, tel_y + 225, tel_w - 48, fuente_pequena, (235, 240, 245)
                )
                pie = fuente_pequena.render("[ENTER] Colgar", True, (240, 90, 90))
            else:
                pie = fuente_pequena.render("[ENTER] Contestar  |  [ESC] Colgar", True, (110, 235, 140))

            pantalla.blit(pie, (tel_x + tel_w // 2 - pie.get_width() // 2, tel_y + tel_h - 45))
            return

        # Pestañas Contactos / Mensajes
        tab_y = tel_y + 42
        color_c = (45, 110, 200) if self.pestana == "contactos" else (42, 50, 66)
        color_m = (45, 110, 200) if self.pestana == "mensajes" else (42, 50, 66)

        pygame.draw.rect(pantalla, color_c, (tel_x + 12, tab_y, 128, 30), border_radius=6)
        pygame.draw.rect(pantalla, color_m, (tel_x + 150, tab_y, 128, 30), border_radius=6)

        txt_c = fuente_pequena.render("Contactos", True, (245, 245, 245))
        txt_m = fuente_pequena.render("Mensajes", True, (245, 245, 245))
        pantalla.blit(txt_c, (tel_x + 42, tab_y + 7))
        pantalla.blit(txt_m, (tel_x + 183, tab_y + 7))

        contenido_y = tab_y + 42

        if self.pestana == "contactos":
            for i, c in enumerate(self.contactos):
                seleccionado = (i == self.indice_seleccion)
                bg = (52, 66, 92) if seleccionado else (36, 43, 58)
                pygame.draw.rect(pantalla, bg, (tel_x + 12, contenido_y, tel_w - 24, 56), border_radius=8)
                if seleccionado:
                    pygame.draw.rect(pantalla, (90, 165, 255), (tel_x + 12, contenido_y, tel_w - 24, 56), 2, border_radius=8)

                nom = fuente.render(c["nombre"], True, (245, 245, 245))
                est = fuente_pequena.render(c["estado"], True, (150, 210, 165))
                pantalla.blit(nom, (tel_x + 24, contenido_y + 8))
                pantalla.blit(est, (tel_x + 24, contenido_y + 32))
                contenido_y += 66

            ayuda = fuente_pequena.render("[ENTER] Llamar  •  [TAB] Mensajes", True, (185, 195, 210))
            pantalla.blit(ayuda, (tel_x + 26, tel_y + tel_h - 32))

        else:
            for i, m in enumerate(self.mensajes):
                seleccionado = (i == self.indice_seleccion)
                bg = (52, 66, 92) if seleccionado else (36, 43, 58)
                pygame.draw.rect(pantalla, bg, (tel_x + 12, contenido_y, tel_w - 24, 78), border_radius=8)
                if seleccionado:
                    pygame.draw.rect(pantalla, (90, 165, 255), (tel_x + 12, contenido_y, tel_w - 24, 78), 2, border_radius=8)

                titulo_m = f"{'• ' if not m['leido'] else ''}{m['remitente']}"
                color_rem = (255, 220, 90) if not m["leido"] else (245, 245, 245)
                rem = fuente_pequena.render(titulo_m, True, color_rem)
                pantalla.blit(rem, (tel_x + 22, contenido_y + 7))

                resumen = m["texto"][:34] + ("..." if len(m["texto"]) > 34 else "")
                txt_res = fuente_pequena.render(resumen, True, (205, 212, 225))
                pantalla.blit(txt_res, (tel_x + 22, contenido_y + 28))
                contenido_y += 86

            # Vista previa completa del mensaje seleccionado
            msg_sel = self.mensajes[self.indice_seleccion]
            pygame.draw.rect(pantalla, (22, 27, 38), (tel_x + 12, tel_y + 305, tel_w - 24, 88), border_radius=8)
            self._dibujar_texto_envuelto(
                pantalla, f"{msg_sel['remitente']}: {msg_sel['texto']}",
                tel_x + 20, tel_y + 312, tel_w - 40, fuente_pequena, (235, 240, 245)
            )

            ayuda = fuente_pequena.render("[TAB] Contactos  •  [↑/↓] Mover", True, (185, 195, 210))
            pantalla.blit(ayuda, (tel_x + 32, tel_y + tel_h - 30))


if __name__ == "__main__":
    tel = SistemaTelefono()
    print("Teléfono de MGFIVE listo con contactos:", [c["nombre"] for c in tel.contactos])