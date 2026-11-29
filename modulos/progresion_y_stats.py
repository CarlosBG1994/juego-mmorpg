"""
Modulo: Progresion y Estadisticas de Snd-Worlds
Mejoras: Multiplicadores por clase y control de eficiencia de zona.
"""

from modulos.integrador import EventBus 

# Límite global (Gestionado por Agente de Mundo)
LIMITE_NIVEL_GLOBAL = 100 

class PersonajeProgresion:
    def __init__(self, nombre: str, raza: str, clase: str):
        self.nombre = nombre
        self.clase = clase # Ahora la clase define eficiencias
        self.nivel = 1
        self.experiencia = 0
        self.experiencia_siguiente = 100
        self.hp_max = 100
        self.stats = {"STR": 10, "INT": 10, "AGI": 10, "VIT": 10, "LUK": 10, "DES": 10}
        self.puntos_libres = 0
        self.kills_en_zona = 0 # Para evitar el grindeo excesivo

    def obtener_eficiencia_clase(self):
        """Devuelve bono de eficiencia según clase."""
        eficiencia = {"STR": 1.0, "INT": 1.0}
        if self.clase in ["Caballero", "Púgil"]: eficiencia["STR"] = 1.05
        if self.clase in ["Mago de Batalla", "Invocador"]: eficiencia["INT"] = 1.05
        return eficiencia

    def ganar_experiencia(self, cantidad: int, zona_id: str):
        """La XP se ajusta según la zona (Fomento de exploración)."""
        self.kills_en_zona += 1
        # Si el jugador lleva más de 50 kills en la misma zona, la XP cae al 80%
        factor_zona = 0.8 if self.kills_en_zona > 50 else 1.0
        
        xp_final = int(cantidad * factor_zona)
        
        if self.nivel >= LIMITE_NIVEL_GLOBAL: return False 
        self.experiencia += xp_final
        # ... (lógica de subida)
