"""
Modulo: Progresion y Estadisticas de Snd-Worlds
Reglas:
- Curva de XP: Inicio fluido hasta nivel 20. A partir de nivel 21, la dificultad aumenta 
  gradualmente de forma acumulativa para premiar la exploración a largo plazo.
- 5 pts libres/nivel, +10 HP max/nivel, Coste 100 Platino.
- Integración total con Agente de Títulos y Agente de Mundo.
"""

from modulos.integrador import EventBus

LIMITE_NIVEL_GLOBAL = 100 
COSTE_REESPECIALIZACION_COBRE = 10_000_000_000
BONOS_DE_TITULO_GLOBALES = {}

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
        self.titulos_activos = []

    def _obtener_factor_crecimiento(self):
        """
        Niveles 1-20: Crecimiento bajo (1.10) para facilitar el inicio.
        Niveles 21+: El factor aumenta progresivamente (0.01 extra por nivel) 
        para que cada nivel sea más difícil de conseguir que el anterior.
        """
        if self.nivel <= 20: 
            return 1.10
        else:
            # A partir del 21, el factor sube gradualmente
            # Ej: nivel 21 -> 1.11, nivel 30 -> 1.20, etc.
            return min(1.50, 1.10 + ((self.nivel - 20) * 0.01))

    def subir_nivel(self):
        self.nivel += 1
        self.puntos_libres += 5
        self.hp_max += 10
        
        factor = self._obtener_factor_crecimiento()
        self.experiencia_siguiente = int(self.experiencia_siguiente * factor)
        
        EventBus.emit("LEVEL_UP", {"jugador": self.nombre, "nivel": self.nivel})

    def ganar_experiencia(self, cantidad: int):
        if self.nivel >= LIMITE_NIVEL_GLOBAL: return False
        
        self.experiencia += cantidad
        EventBus.emit("XP_UPDATE", {"jugador": self.nombre, "xp": self.experiencia})
        
        while self.experiencia >= self.experiencia_siguiente and self.nivel < LIMITE_NIVEL_GLOBAL:
            self.experiencia -= self.experiencia_siguiente
            self.subir_nivel()
        return True

    # --- RESTO DE MÉTODOS (ASIGNAR PUNTOS, TITULOS, DERIVADAS) MANTENIDOS ---
    
    def registrar_titulo_agente(self, id_titulo: str, bonos_dict: dict = None) -> bool:
        if id_titulo not in self.titulos_activos:
            self.titulos_activos.append(id_titulo)
            if bonos_dict: BONOS_DE_TITULO_GLOBALES[id_titulo] = bonos_dict
            return True
        return False

    def obtener_stats_derivadas(self) -> dict:
        b = {k: sum(BONOS_DE_TITULO_GLOBALES.get(t, {}).get(k, 0) for t in self.titulos_activos) 
             for k in self.stats.keys()}
        c = 0.05 if self.clase in ["Caballero", "Púgil", "Mago de Batalla", "Invocador"] else 0
        final = {k: (v * (1.05 if (c > 0 and k in ["STR", "INT"]) else 1.0)) + (v * b.get(k, 0)) 
                 for k, v in self.stats.items()}
        
        return {
            "Daño_Fisico": final["STR"] * 2,
            "Defensa": (final["VIT"] * 1.5) + (final["STR"] * 0.5),
            "Poder_Magico": final["INT"] * 2,
            "Precision": (final["DES"] * 2) + (final["AGI"] * 0.5),
            "Evasion": (final["AGI"] * 1.2) + (final["LUK"] * 0.3),
            "Critico": (final["LUK"] * 0.5) + (final["DES"] * 0.2)
        }
