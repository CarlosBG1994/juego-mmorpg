"""
Modulo: Progresion y Estadisticas de Snd-Worlds
Reglas:
- Nivel 1 a 300 (Progresivo).
- Progresión: 5 pts libres/nivel, +10 HP max/nivel, Curva XP 30%.
- Reespecialización: Coste fijo 100 Platino.
- Sistema Híbrido de Títulos: 
    1. Rango (automáticos por nivel).
    2. Prestigio (inyectados por Agente de Historia).
"""

from modulos.integrador import EventBus 

# Límite global (Gestionado por Agente de Mundo)
LIMITE_NIVEL_GLOBAL = 100 

# Diccionario maestro que el Agente de Historia llenará con los títulos activos
BONOS_DE_TITULO_GLOBALES = {
    # Ejemplo: "Matadragones": {"STR": 0.05, "VIT": 0.02}
}

class PersonajeProgresion:
    def __init__(self, nombre: str, raza: str, clase: str):
        self.nombre = nombre
        self.clase = clase
        self.nivel = 1
        self.experiencia = 0
        self.experiencia_siguiente = 100
        self.hp_max = 100
        self.stats = {"STR": 10, "INT": 10, "AGI": 10, "VIT": 10, "LUK": 10, "DES": 10}
        self.puntos_libres = 0
        self.kills_en_zona = 0
        self.titulos_activos = [] 

    def obtener_bono_titulo(self):
        """Consulta al Agente de Historia los bonos activos según los títulos del jugador."""
        total_bono = {"STR": 0, "INT": 0, "AGI": 0, "VIT": 0, "LUK": 0, "DES": 0}
        
        for titulo in self.titulos_activos:
            bonos = BONOS_DE_TITULO_GLOBALES.get(titulo, {})
            for stat, valor in bonos.items():
                if stat in total_bono:
                    total_bono[stat] += valor
        return total_bono

    def obtener_eficiencia_clase(self):
        """Bono natural de la clase."""
        eficiencia = {"STR": 1.0, "INT": 1.0, "AGI": 1.0, "VIT": 1.0, "LUK": 1.0, "DES": 1.0}
        if self.clase in ["Caballero", "Púgil"]: eficiencia["STR"] += 0.05
        if self.clase in ["Mago de Batalla", "Invocador"]: eficiencia["INT"] += 0.05
        return eficiencia

    def obtener_stats_derivadas(self):
        """Calcula el poder final combinando Stats Base, Clase y Títulos."""
        b = self.obtener_bono_titulo() 
        c = self.obtener_eficiencia_clase() 
        
        # Fórmula: (Base * Bono_Clase) + (Base * Bono_Titulo)
        final = {k: v * c.get(k, 1.0) + (v * b.get(k, 0)) for k, v in self.stats.items()}
        
        return {
            "Daño_Fisico": final["STR"] * 2,
            "Defensa": (final["VIT"] * 1.5) + (final["STR"] * 0.5),
            "Poder_Magico": final["INT"] * 2,
            "Precision": (final["DES"] * 2) + (final["AGI"] * 0.5),
            "Evasion": (final["AGI"] * 1.2) + (final["LUK"] * 0.3),
            "Critico": (final["LUK"] * 0.5) + (final["DES"] * 0.2)
        }

    def ganar_experiencia(self, cantidad: int, zona_id: str):
        self.kills_en_zona += 1
        factor_zona = 0.8 if self.kills_en_zona > 50 else 1.0
        self.experiencia += int(cantidad * factor_zona)
        
        while self.experiencia >= self.experiencia_siguiente and self.nivel < LIMITE_NIVEL_GLOBAL:
            self.experiencia -= self.experiencia_siguiente
            self.subir_nivel()
        return True

    def subir_nivel(self):
        self.nivel += 1
        self.puntos_libres += 5
        self.hp_max += 10
        self.experiencia_siguiente = int(self.experiencia_siguiente * 1.30)
        EventBus.emit("LEVEL_UP", {"jugador": self.nombre, "nivel": self.nivel})

    def asignar_puntos(self, estadistica: str, cantidad: int):
        est = estadistica.upper()
        if est in self.stats and cantidad <= self.puntos_libres:
            self.stats[est] += cantidad
            self.puntos_libres -= cantidad
            return True, "Puntos asignados."
        return False, "Error en asignación."
