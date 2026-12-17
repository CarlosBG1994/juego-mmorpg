"""
Modulo: Monturas de Snd-Worlds
Gestiona todo el ciclo de vida de las monturas: 
Identidad, Economía, Mantenimiento, Cría, Eventos, Logros e Interacción.
"""

import random

# --- ESTRUCTURAS BASE ---
MOBILIARIO_RACIAL = {
    "Humano": {"nombre": "Pesebre de Roble Real", "bonus": 0.07, "precio": 1500},
    "Elfo": {"nombre": "Cuna de Cristal Élfico", "bonus": 0.10, "precio": 3000},
    "Enano": {"nombre": "Forja de Descanso Rúnico", "bonus": 0.08, "precio": 2500},
    "Hombre Bestia": {"nombre": "Tótem de Piel de Bestia", "bonus": 0.06, "precio": 1200}
}

class Montura:
    def __init__(self, id_montura, nombre, velocidad, bono_carga, precio, rareza, pasiva, visual, buff=None):
        self.id = id_montura
        self.nombre = nombre
        self.velocidad = velocidad
        self.bono_carga = bono_carga
        self.precio = precio
        self.rareza = rareza
        self.pasiva = pasiva
        self.visual = visual
        self.buff = buff or {"stat": None, "valor": 0}
        self.fatiga = 0
        self.nivel_maestria = 1

    def entrenar(self):
        if self.nivel_maestria < 10:
            self.nivel_maestria += 1
            self.velocidad *= 1.05
            return True
        return False

# --- LOGICA DE INTEGRACION ---
def calcular_velocidad_grupo(grupo_jugadores):
    velocidades = [j.montura.velocidad for j in grupo_jugadores if j.montura]
    return min(velocidades) * 1.2 if velocidades else 1.0

def verificar_derribo_jefe(jugador, ataque_jefe):
    if not jugador.montura: return False
    resistencia = (0.5 if jugador.montura.rareza == "Común" else 0.8) + (jugador.montura.nivel_maestria * 0.02)
    if random.random() > (resistencia * ataque_jefe.get("poder_derribo", 0.5)):
        jugador.montura = None
        return True, "¡Derribado!"
    return False, "Has resistido."

class SistemaCria:
    @staticmethod
    def cruzar(padre, madre):
        # Lógica de herencia y mutación del 15%
        nueva_vel = round((padre.velocidad + madre.velocidad) / 2 * (1.15 if random.random() < 0.15 else 1.0), 2)
        return nueva_vel

# --- FIN DEL MODULO ---
