"""
Modulo: Progresion y Estadisticas de Snd-Worlds
Actualización: Curva dinámica de XP y control de Ascensión de Continentes.
"""

from modulos.integrador import EventBus 

CONTINENTES_Y_LIMITES = {
    "Continente Primordial": 100,
    "Archipielago de los Vientos": 150,
    "Continente Abisal de los Demonios": 200,
    "Continente Celestial de los Angeles": 250,
    "Nucleo Central de Comercio y Nexo Global": 300
}

COSTE_REESPECIALIZACION_PLATINO = 100

class PersonajeProgresion:
    def __init__(self, nombre: str, raza: str, clase: str, subforma: str = None):
        # ... (Mantengo init original para no romper nada)
        self.nombre = nombre
        self.raza = raza
        self.clase = clase
        self.nivel = 1
        self.experiencia = 0
        self.experiencia_siguiente = 100
        self.hp_max = 100
        self.puntos_libres = 0
        self.stats = {"STR": 10, "INT": 10, "AGI": 10, "VIT": 10, "LUK": 10, "DES": 10}
        self.continente_actual = "Continente Primordial"
        self.bloqueo_ascension = False # Nueva bandera para el sistema de hitos

    def ganar_experiencia(self, cantidad: int):
        # Si el jugador llegó al límite del continente, no sube más hasta ascender
        if self.bloqueo_ascension: return 0
        
        self.experiencia += cantidad
        EventBus.emit("XP_UPDATE", {"jugador": self.nombre, "xp_actual": self.experiencia, "xp_requerida": self.experiencia_siguiente})
        
        while self.experiencia >= self.experiencia_siguiente:
            self.experiencia -= self.experiencia_siguiente
            self.subir_nivel()

    def subir_nivel(self):
        limite_actual = CONTINENTES_Y_LIMITES.get(self.continente_actual, 100)
        
        if self.nivel >= limite_actual:
            self.bloqueo_ascension = True
            return # El jugador debe realizar la misión de ascensión

        self.nivel += 1
        self.puntos_libres += 5 
        self.hp_max += 10 
        
        # Mejora: Curva dinámica (más difícil en niveles altos)
        factor_esfuerzo = 1.15 if self.nivel < 100 else 1.20
        self.experiencia_siguiente = int(self.experiencia_siguiente * factor_esfuerzo)
        
        EventBus.emit("LEVEL_UP", {"jugador": self.nombre, "nuevo_nivel": self.nivel})

    def ascender_continente(self, nuevo_continente: str):
        """Permite desbloquear el siguiente límite de nivel."""
        if nuevo_continente in CONTINENTES_Y_LIMITES:
            self.continente_actual = nuevo_continente
            self.bloqueo_ascension = False
            return True
        return False

    # ... (Resto de métodos permanecen intactos)
    def asignar_puntos(self, estadistica: str, cantidad: int):
        if estadistica.upper() in self.stats and 0 < cantidad <= self.puntos_libres:
            self.stats[estadistica.upper()] += cantidad
            self.puntos_libres -= cantidad
            return True, "Puntos asignados."
        return False, "Error en asignación."
