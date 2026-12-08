import math
import pygame

class SistemaMisiones:

    def __init__(self):
        self.misiones = [
            {
                "numero": 1,
                "nombre": "Despertando en el barrio",
                "objetivo": "Revisa tu teléfono [T] para ver qué dice Ceky",
                "estado": "Activa",
                "tipo": "telefono",
                "objetivo_x": None,
                "objetivo_y": None,
                "recompensa": 0,
                "dialogo": []
            },
            {
                "numero": 2,
                "nombre": "¿Klok, dónde tú estás?",
                "objetivo": "Baja pa'l Bloque del Coro en la Anacaona (a pie o en tu 115)",
                "estado": "Bloqueada",
                "tipo": "ubicacion",
                "objetivo_x": 895,
                "objetivo_y": 355,
                "recompensa": 500,
                "dialogo": [
                    ("Ceky", "¡Klok Mynor! Llegaste rápido, ya Abrah viene bajando en su motor."),
                    ("Mynor", "Ah ya to frío y kloke, ¿cuál eh la vuelta de hoy?"),
                    ("Ceky", "Yo te digo ahora manito, deja que Abrah frene."),
                    ("Abrah", "Klok Mynor, vamos a dar una vuelta primero pa' calentar los motores."),
                    ("Mynor", "Ese motor tuyo no corre JAJA pero vamos a darle."),
                    ("Abrah", "JAJA tú va a ve si corre o no.")
                ]
            },
            {
                "numero": 3,
                "nombre": "Llegó Abrah",
                "objetivo": "Comparte con Ceky y Abrah en el Bloque [E] antes de salir",
                "estado": "Bloqueada",
                "tipo": "ubicacion",
                "objetivo_x": 895,
                "objetivo_y": 355,
                "recompensa": 500,
                "dialogo": [
                    ("Abrah", "Er hueso, ¿y qué fue, le diste lima fue, Mynor?"),
                    ("Mynor", "JAJAJAJ."),
                    ("Ceky", "Arranquen adelante que vamos a dar una vuelta por la Av. Los Restauradores.")
                ]
            },
            {
                "numero": 4,
                "nombre": "Una vuelta por el distrito",
                "objetivo": "Recorre Sabana Perdida hasta la Av. Los Restauradores",
                "estado": "Bloqueada",
                "tipo": "ubicacion",
                "objetivo_x": 1785,
                "objetivo_y": 385,
                "recompensa": 1500,
                "dialogo": [
                    ("Ceky", "¡Duro! Ya dimos la vuelta por el sector. Vamos de regreso pa'l bloque."),
                    ("Abrah", "Mynor anda duro hoy en ese 115, ¡vamos allá!")
                ]
            }
        ]
        self.indice_activa = 0
        self.todas_completadas = False

    def mostrar_misiones(self):
        print("=== MISIONES MGFIVE ===")

        for mision in self.misiones:
            print(
                mision["numero"],
                "-",
                mision["nombre"],
                "-",
                mision["estado"]
            )

    def mision_actual(self):
        if self.todas_completadas or self.indice_activa >= len(self.misiones):
            return None
        return self.misiones[self.indice_activa]

    def esta_en_objetivo(self, x, y, radio=65):
        mision = self.mision_actual()
        if mision is None or mision["objetivo_x"] is None:
            return False
        dist = math.hypot(mision["objetivo_x"] - x, mision["objetivo_y"] - y)
        return dist <= radio

    def verificar_evento_telefono(self, telefono, dialogos):
        mision = self.mision_actual()
        if mision is not None and mision["numero"] == 1 and telefono.abierto:
            self.completar_actual(personaje=None, telefono=None)
            telefono.recibir_llamada(
                "Ceky",
                "Klok, ¿dónde tú estás? Baja pa' acá, que tamo' por el bloque."
            )
            dialogos.iniciar([
                ("Ceky", "Klok, ¿dónde tú estás?"),
                ("Mynor", "Aquí en la casa, kloke?"),
                ("Ceky", "Baja pa' acá, que tamo' por el bloque."),
                ("Mynor", "Dale, yo freno ahora.")
            ])

    def completar_actual(self, personaje=None, telefono=None):
        mision = self.mision_actual()
        if mision is None:
            return

        mision["estado"] = "Completada"
        if personaje is not None:
            personaje.dinero += mision["recompensa"]

        if self.indice_activa + 1 < len(self.misiones):
            self.indice_activa += 1
            siguiente = self.misiones[self.indice_activa]
            siguiente["estado"] = "Activa"
        else:
            self.todas_completadas = True
            if telefono is not None:
                telefono.recibir_mensaje(
                    "Ceky",
                    "Klok, cuando quieras seguimos con la vuelta del primer teteo."
                )

    def dibujar_marcador(self, pantalla, cam_x, cam_y, fuente_pequena):
        mision = self.mision_actual()
        if mision is None or mision["objetivo_x"] is None:
            return

        mx = int(mision["objetivo_x"] - cam_x)
        my = int(mision["objetivo_y"] - cam_y)

        pulso = int(abs(math.sin(pygame.time.get_ticks() * 0.005)) * 7)
        pygame.draw.circle(pantalla, (255, 205, 50), (mx, my), 24 + pulso, 3)
        pygame.draw.circle(pantalla, (235, 65, 55), (mx, my), 10)

        etiqueta = fuente_pequena.render(f"Misión {mision['numero']}: {mision['nombre']}", True, (255, 230, 110))
        pantalla.blit(etiqueta, (mx - etiqueta.get_width() // 2, my - 42))

    def dibujar_hud(self, pantalla, fuente, fuente_pequena):
        mision = self.mision_actual()
        pygame.draw.rect(pantalla, (20, 24, 34), (15, 82, 495, 56), border_radius=8)

        if mision is not None:
            titulo_m = fuente.render(f"MISIÓN {mision['numero']}: {mision['nombre'].upper()}", True, (255, 215, 75))
            obj_m = fuente_pequena.render(mision["objetivo"], True, (230, 235, 245))
            pantalla.blit(titulo_m, (26, 88))
            pantalla.blit(obj_m, (26, 113))
        else:
            titulo_m = fuente.render("VUELTA INICIAL COMPLETADA", True, (90, 225, 135))
            obj_m = fuente_pequena.render("Explora Sabana Perdida libremente o revisa tu teléfono [T]", True, (230, 235, 245))
            pantalla.blit(titulo_m, (26, 88))
            pantalla.blit(obj_m, (26, 113))

if __name__ == "__main__":
    sistema = SistemaMisiones()
    sistema.mostrar_misiones()