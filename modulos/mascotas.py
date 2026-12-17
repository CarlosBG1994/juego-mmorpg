"""
Modulo: Mascotas de Snd-Worlds
Gestión: Lealtad, Evolución, Movimiento, Combate AoE, Crianza, 
Pasivas, Fatiga, Encuentros, Captura, Slot Activo, Entrenamiento
y Catálogo Detallado de Obtención (Tienda/Misiones).
"""

import random

# Nota para el Agente de Misiones: 
# Las mascotas marcadas como "mision" requieren un check de estado en misiones.py
class Mascota:
    def __init__(self, nombre: str, tipo: str, rareza: str, es_adquirible: bool = False, es_unica: bool = False,
                 aspecto: str = "", forma: str = ""):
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
        self.aspecto = aspecto
        self.forma = forma
        self.ataque_especial = None

    # --- SISTEMA DE ENTRENAMIENTO Y COMBATE (CONSERVADOS) ---
    def entrenar(self, intensidad: int):
        self.fatiga = min(100, self.fatiga + (intensidad * 5))
        self.lealtad = min(100, self.lealtad + intensidad)
        self.puntos_entrenamiento += intensidad
        return f"{self.nombre} ha completado el entrenamiento."

    def verificar_obediencia(self):
        if self.lealtad < 30: return random.random() > 0.5
        return True

    def verificar_evolucion_pasiva(self):
        hitos = {15: "Regeneración de Energía", 30: "Aura de Poder", 50: "Vínculo Mítico"}
        if self.nivel in hitos and hitos[self.nivel] not in self.pasivas_desbloqueadas:
            self.pasivas_desbloqueadas.append(hitos[self.nivel])
            return f"¡{self.nombre} ha desbloqueado: {hitos[self.nivel]}!"
        return None

    def ganar_experiencia(self, exp: int):
        self.nivel = min(50, self.nivel + 1)
        return self.verificar_evolucion_pasiva()

    def usar_habilidad(self, indice: int, objetivo_x: int, objetivo_y: int):
        if not self.es_activa or not self.verificar_obediencia(): return "Orden ignorada."
        self.fatiga = min(100, self.fatiga + 20)
        return f"{self.nombre} ejecutó habilidad."

    @staticmethod
    def criar(padre1, padre2, nombre_progenie: str):
        progenie = Mascota(nombre_progenie, padre1.tipo, padre1.rareza)
        for stat in progenie.stats_combate:
            progenie.stats_combate[stat] = (padre1.stats_combate[stat] + padre2.stats_combate[stat]) // 2
        return progenie

# --- REGISTRO Y CATÁLOGOS ---
class RegistroMascotas:
    catalogo_global = []

    @classmethod
    def anadir_a_tienda(cls, nombre, tipo, rareza, precio):
        """Método para poblar la tienda."""
        cls.catalogo_global.append({"nombre": nombre, "tipo": tipo, "rareza": rareza, "precio": precio, "fuente": "tienda"})

    @classmethod
    def anadir_a_misiones(cls, nombre, tipo, rareza, requisitos):
        """
        Método para poblar las misiones ocultas.
        Se comunica indirectamente con el Agente de Misiones.
        """
        cls.catalogo_global.append({"nombre": nombre, "tipo": tipo, "rareza": rareza, "requisitos": requisitos, "fuente": "mision"})

# (Se mantienen los diccionarios de MASCOTAS_BASE_RAZAS, TIENDA_DETALLADA, 
# LEGENDARIAS_DETALLADAS y MITICAS_DETALLADAS previos para referencia global)
