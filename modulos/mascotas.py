"""
Modulo: Mascotas de Snd-Worlds
Gestión: Lealtad, Evolución, Movimiento, Combate AoE, Crianza, 
Pasivas, Fatiga, Encuentros, Captura, Slot Activo, Evolución y Entrenamiento.
"""

import random

class Mascota:
    def __init__(self, nombre: str, tipo: str, rareza: str, es_adquirible: bool = False, es_unica: bool = False):
        self.nombre = nombre
        self.tipo = tipo
        self.rareza = rareza
        self.nivel = 1
        self.lealtad = 20
        self.posicion = {"x": 0, "y": 0}
        self.rango_movimiento = 3
        self.stats_combate = {"ATK": 10, "DEF": 10, "VEL": 10}
        self.energia = 100
        self.fatiga = 0
        self.puntos_entrenamiento = 0 
        self.habilidades_pasivas = {} 
        self.equipamiento = {"collar": None, "talisman": None} 
        self.habilidades_activas = [] 
        self.es_activa = False 
        self.pasivas_desbloqueadas = []

    # --- NUEVO: SISTEMA DE ENTRENAMIENTO ---
    def entrenar(self, intensidad: int):
        """Mejora la lealtad y los puntos de entrenamiento a cambio de fatiga."""
        self.fatiga = min(100, self.fatiga + (intensidad * 5))
        self.lealtad = min(100, self.lealtad + intensidad)
        self.puntos_entrenamiento += intensidad
        return f"{self.nombre} ha completado el entrenamiento. Lealtad: {self.lealtad}."

    def verificar_obediencia(self):
        """Probabilidad de que la mascota ignore una orden si la lealtad es baja."""
        if self.lealtad < 30:
            return random.random() > 0.5 # 50% de probabilidad de fallar la orden
        return True

    # --- MANTENEMOS TODO LO ANTERIOR ---
    def verificar_evolucion_pasiva(self):
        hitos = {15: "Regeneración de Energía", 30: "Aura de Poder", 50: "Vínculo Mítico"}
        if self.nivel in hitos and hitos[self.nivel] not in self.pasivas_desbloqueadas:
            self.pasivas_desbloqueadas.append(hitos[self.nivel])
            return f"¡{self.nombre} ha desbloqueado la pasiva: {hitos[self.nivel]}!"
        return None

    def ganar_experiencia(self, exp: int):
        self.nivel = min(50, self.nivel + 1)
        return self.verificar_evolucion_pasiva()

    @staticmethod
    def cambiar_mascota_activa(lista_mascotas, nombre_nueva_activa):
        for m in lista_mascotas:
            m.es_activa = (m.nombre == nombre_nueva_activa)
        return f"La mascota {nombre_nueva_activa} ahora te acompaña."

    @staticmethod
    def intentar_captura(mascota_salvaje, jugador_luk: int, tipo_objeto: str):
        multiplicadores = {"Lazo Común": 1.0, "Red Rúnica": 1.5, "Jaula Estelar": 2.5}
        prob_base = 30 + (jugador_luk // 2)
        chance_total = prob_base * multiplicadores.get(tipo_objeto, 1.0)
        
        if random.randint(1, 100) <= chance_total:
            mascota_salvaje.lealtad = 50 
            return True, "¡Captura exitosa!"
        return False, "La criatura escapó."

    @staticmethod
    def buscar_mascota_salvaje(zona_id: str):
        if random.randint(1, 100) > 80:
            return Mascota(f"Espíritu Salvaje de {zona_id}", "Bestia", "Común", False, True)
        return None

    @staticmethod
    def criar(padre1, padre2, nombre_progenie: str):
        progenie = Mascota(nombre_progenie, padre1.tipo, padre1.rareza)
        for stat in progenie.stats_combate:
            progenie.stats_combate[stat] = (padre1.stats_combate[stat] + padre2.stats_combate[stat]) // 2
        progenie.habilidades_pasivas.update(padre1.habilidades_pasivas)
        return progenie

    def moverse(self, nueva_x: int, nueva_y: int):
        if not self.es_activa or not self.verificar_obediencia(): return False, "Orden ignorada."
        self.posicion["x"] = nueva_x
        self.posicion["y"] = nueva_y
        return True, "Desplazado."

    def usar_habilidad(self, indice: int, objetivo_x: int, objetivo_y: int):
        if not self.es_activa or not self.verificar_obediencia(): return "Orden ignorada."
        self.fatiga = min(100, self.fatiga + 20)
        return f"{self.nombre} ejecutó habilidad."

# --- GESTOR Y CATÁLOGOS ---
class RegistroMascotas:
    catalogo_global = []
    @classmethod
    def anadir_mascota(cls, nombre, tipo, rareza, es_adquirible=False):
        cls.catalogo_global.append({"nombre": nombre, "tipo": tipo, "rareza": rareza})
        return f"Mascota '{nombre}' registrada."
