import json
import os
import pygame


class EstadoJuego:

    def __init__(self, archivo_guardado="partida_mgfive.json"):
        self.juego_activo = True
        self.partida_iniciada = True
        self.modo = "Un jugador"
        self.archivo_guardado = archivo_guardado

        # Sistema de amistades y relaciones
        self.relaciones = {
            "Cek": {"nivel": 75, "estado": "Hermano del bloque"},
            "Abrah": {"nivel": 70, "estado": "Pana full"},
            "Kim": {"nivel": 60, "estado": "Interés romántico"}
        }

        # Sistema de propiedades
        self.propiedades = [
            {
                "nombre": "Casa de Mynor (Calle 28)",
                "precio": 0,
                "comprada": True,
                "x": 290,
                "y": 1225
            },
            {
                "nombre": "Apartamento Lotes y Servicios",
                "precio": 2000,
                "comprada": False,
                "x": 1110,
                "y": 585
            }
        ]

        # Punto de economía: Colmado
        self.colmado = {
            "nombre": "Colmado La Esquina",
            "x": 605,
            "y": 1225,
            "producto": "Combo Picapollo + Refresco",
            "precio": 350
        }

        self.mensaje_alerta = ""
        self.tiempo_alerta = 0

    def mostrar_estado(self):
        print("=== ESTADO DE MGFIVE ===")
        print("Juego activo:", self.juego_activo)
        print("Partida iniciada:", self.partida_iniciada)
        print("Modo:", self.modo)

    def notificar(self, texto, duracion_ms=3000):
        self.mensaje_alerta = texto
        self.tiempo_alerta = pygame.time.get_ticks() + duracion_ms

    def subir_amistad(self, personaje, puntos):
        if personaje in self.relaciones:
            nuevo = min(100, self.relaciones[personaje]["nivel"] + puntos)
            self.relaciones[personaje]["nivel"] = nuevo

            if nuevo >= 90:
                self.relaciones[personaje]["estado"] = "Inseparables"
            elif nuevo >= 75:
                self.relaciones[personaje]["estado"] = "Confianza máxima"

    def interactuar_mundo(self, mynor):
        # Comprar en el colmado
        if (
            abs(mynor.x - self.colmado["x"]) <= 55
            and abs(mynor.y - self.colmado["y"]) <= 55
        ):
            precio = self.colmado["precio"]

            if mynor.dinero >= precio:
                mynor.dinero -= precio
                self.notificar(
                    f"Compraste {self.colmado['producto']} (-RD${precio})"
                )
            else:
                self.notificar(f"No te alcanza: necesitas RD${precio}")

            return True

        # Comprar propiedades
        for prop in self.propiedades:
            if not prop["comprada"]:
                if (
                    abs(mynor.x - prop["x"]) <= 60
                    and abs(mynor.y - prop["y"]) <= 60
                ):
                    if mynor.dinero >= prop["precio"]:
                        mynor.dinero -= prop["precio"]
                        prop["comprada"] = True
                        self.notificar(
                            f"¡Propiedad comprada! {prop['nombre']}"
                        )
                    else:
                        self.notificar(
                            f"{prop['nombre']}: cuesta RD${prop['precio']:,}"
                        )

                    return True

        return False

    def guardar_partida(self, mynor, misiones):
        datos = {
            "x": mynor.x,
            "y": mynor.y,
            "dinero": mynor.dinero,
            "indice_mision": misiones.indice_activa,
            "todas_completadas": misiones.todas_completadas,
            "relaciones": self.relaciones,
            "propiedades_compradas": [
                p["comprada"] for p in self.propiedades
            ]
        }

        try:
            with open(self.archivo_guardado, "w", encoding="utf-8") as archivo:
                json.dump(datos, archivo, indent=4, ensure_ascii=False)

            self.notificar("Partida guardada correctamente [F5]")
            print(
                "MGFIVE: PARTIDA GUARDADA EN:",
                os.path.abspath(self.archivo_guardado)
            )

        except (OSError, TypeError, ValueError) as error:
            self.notificar("Error al guardar la partida")
            print("MGFIVE: ERROR AL GUARDAR:", error)

    def cargar_partida(self, mynor, misiones):
        if not os.path.exists(self.archivo_guardado):
            self.notificar("No hay ninguna partida guardada todavía")
            print("MGFIVE: NO EXISTE ARCHIVO DE GUARDADO")
            return

        try:
            with open(self.archivo_guardado, "r", encoding="utf-8") as archivo:
                datos = json.load(archivo)

            mynor.x = float(datos.get("x", 290))
            mynor.y = float(datos.get("y", 1255))
            mynor.dinero = int(datos.get("dinero", 0))

            misiones.indice_activa = int(
                datos.get("indice_mision", 0)
            )
            misiones.todas_completadas = bool(
                datos.get("todas_completadas", False)
            )

            for i, mision in enumerate(misiones.misiones):
                if misiones.todas_completadas or i < misiones.indice_activa:
                    mision["estado"] = "Completada"
                elif i == misiones.indice_activa:
                    mision["estado"] = "Activa"
                else:
                    mision["estado"] = "Bloqueada"

            if "relaciones" in datos:
                for personaje, valores in datos["relaciones"].items():
                    if personaje in self.relaciones:
                        self.relaciones[personaje].update(valores)

            compradas = datos.get("propiedades_compradas", [])

            for i, estado_comp in enumerate(compradas):
                if i < len(self.propiedades):
                    self.propiedades[i]["comprada"] = bool(estado_comp)

            self.notificar("Partida cargada correctamente [F9]")
            print("MGFIVE: PARTIDA CARGADA CORRECTAMENTE")

        except (OSError, json.JSONDecodeError, TypeError, ValueError) as error:
            self.notificar("Error al cargar la partida")
            print("MGFIVE: ERROR AL CARGAR:", error)

    def dibujar_puntos_mapa(self, pantalla, cam_x, cam_y, fuente_pequena):
        # Dibujar colmado
        cx = int(self.colmado["x"] - cam_x)
        cy = int(self.colmado["y"] - cam_y)

        pygame.draw.circle(
            pantalla, (55, 195, 115), (cx, cy), 14
        )
        pygame.draw.circle(
            pantalla, (245, 245, 245), (cx, cy), 14, 2
        )

        lbl_c = fuente_pequena.render(
            f"{self.colmado['nombre']} (RD${self.colmado['precio']})",
            True,
            (150, 245, 185)
        )
        pantalla.blit(
            lbl_c,
            (cx - lbl_c.get_width() // 2, cy - 32)
        )

        # Dibujar propiedades
        for prop in self.propiedades:
            px = int(prop["x"] - cam_x)
            py = int(prop["y"] - cam_y)

            color = (
                (70, 150, 245)
                if prop["comprada"]
                else (245, 165, 50)
            )

            pygame.draw.rect(
                pantalla,
                color,
                (px - 12, py - 12, 24, 24),
                border_radius=5
            )
            pygame.draw.rect(
                pantalla,
                (245, 245, 245),
                (px - 12, py - 12, 24, 24),
                2,
                border_radius=5
            )

            texto_prop = (
                prop["nombre"]
                if prop["comprada"]
                else f"EN VENTA: {prop['nombre']} (RD${prop['precio']:,})"
            )

            lbl_p = fuente_pequena.render(
                texto_prop, True, (235, 240, 250)
            )
            pantalla.blit(
                lbl_p,
                (px - lbl_p.get_width() // 2, py - 32)
            )

    def dibujar_hud_relaciones(self, pantalla, fuente_pequena):
        pygame.draw.rect(
            pantalla,
            (20, 24, 34),
            (15, 144, 495, 34),
            border_radius=8
        )

        cek = self.relaciones["Cek"]["nivel"]
        abrah = self.relaciones["Abrah"]["nivel"]
        kim = self.relaciones["Kim"]["nivel"]

        txt = (
            f"Amistades: Cek {cek}% • Abrah {abrah}% • Kim {kim}%"
            " | [F5] Guardar [F9] Cargar"
        )

        img = fuente_pequena.render(
            txt, True, (200, 215, 235)
        )
        pantalla.blit(img, (26, 152))

        if (
            self.mensaje_alerta
            and pygame.time.get_ticks() < self.tiempo_alerta
        ):
            w = fuente_pequena.size(self.mensaje_alerta)[0] + 28

            pygame.draw.rect(
                pantalla,
                (25, 32, 48),
                (500 - w // 2, 188, w, 34),
                border_radius=8
            )
            pygame.draw.rect(
                pantalla,
                (90, 225, 135),
                (500 - w // 2, 188, w, 34),
                2,
                border_radius=8
            )

            alerta_img = fuente_pequena.render(
                self.mensaje_alerta,
                True,
                (245, 250, 255)
            )
            pantalla.blit(
                alerta_img,
                (500 - w // 2 + 14, 196)
            )


if __name__ == "__main__":
    sistema = EstadoJuego()
    sistema.mostrar_estado()