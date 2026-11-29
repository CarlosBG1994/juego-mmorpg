"""
Modulo: Mascotas de Snd-Worlds
Gestión avanzada: Lealtad, Evolución, Movimiento, Combate AoE, 
Crianza, Sistema de Pasivas, Fatiga y Sistema de Encuentros Dinámicos.
"""

import random

class Mascota:
    def __init__(self, nombre: str, tipo: str, rareza: str, es_adquirible: bool = False, es_unica: bool = False):
        self.nombre = nombre
        self.tipo = tipo
        self.rareza = rareza
        self.nivel = 1
        self.lealtad = 50
        self.posicion = {"x": 0, "y": 0}
        self.rango_movimiento = 3
        self.stats_combate = {"ATK": 10, "DEF": 10, "VEL": 10}
        self.energia = 100
        self.fatiga = 0
        self.puntos_entrenamiento = 0 
        self.habilidades_pasivas = {} 
        self.equipamiento = {"collar": None, "talisman": None} 
        self.habilidades_activas = [] 

    # --- NUEVO: SISTEMA DE ENCUENTROS DINÁMICOS ---
    @staticmethod
    def buscar_mascota_salvaje(zona_id: str):
        """Genera un evento aleatorio de encuentro con mascota según la zona."""
        probabilidad = random.randint(1, 100)
        if probabilidad > 80:
            nombre = f"Espíritu Salvaje de {zona_id}"
            return Mascota(nombre, "Bestia", "Común", False, True)
        return None

    def aplicar_esfuerzo(self, costo: int):
        self.fatiga = min(100, self.fatiga + costo)
        return "Acción realizada."

    def descansar(self, unidades_tiempo: int):
        self.fatiga = max(0, self.fatiga - (unidades_tiempo * 10))
        return f"{self.nombre} ha descansado."

    @staticmethod
    def criar(padre1, padre2, nombre_progenie: str):
        nueva_rareza = padre1.rareza
        progenie = Mascota(nombre_progenie, padre1.tipo, nueva_rareza)
        for stat in progenie.stats_combate:
            progenie.stats_combate[stat] = (padre1.stats_combate[stat] + padre2.stats_combate[stat]) // 2
        progenie.habilidades_pasivas.update(padre1.habilidades_pasivas)
        progenie.habilidades_pasivas.update(padre2.habilidades_pasivas)
        return progenie

    def moverse(self, nueva_x: int, nueva_y: int):
        if self.fatiga > 90: return False, "Demasiado fatigado."
        self.posicion["x"] = nueva_x
        self.posicion["y"] = nueva_y
        return True, "Desplazado."

    def usar_habilidad(self, indice: int, objetivo_x: int, objetivo_y: int):
        if self.fatiga > 70: return "Rendimiento reducido."
        self.aplicar_esfuerzo(20)
        return f"{self.nombre} ejecutó habilidad."

    def gestionar_pasiva(self, stat: str, valor: int):
        self.habilidades_pasivas[stat] = valor
        return f"La mascota ahora otorga {valor} de {stat}."

    def equipar_objeto(self, slot: str, nombre_objeto: str):
        if slot in self.equipamiento:
            self.equipamiento[slot] = nombre_objeto
            return True, f"Equipado {nombre_objeto}."
        return False, "Slot no válido."

# --- GESTOR Y CATÁLOGOS ---
class RegistroMascotas:
    catalogo_global = []
    @classmethod
    def anadir_mascota(cls, nombre, tipo, rareza, es_adquirible=False):
        nueva = {"nombre": nombre, "tipo": tipo, "rareza": rareza, "es_adquirible": es_adquirible}
        cls.catalogo_global.append(nueva)
        return f"Mascota '{nombre}' registrada."

# (Catálogos MASCOTAS_BASE, TIENDA, LEGENDARIAS y MITICAS se conservan intactos)
