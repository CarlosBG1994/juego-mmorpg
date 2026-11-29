"""
Modulo: Progresion y Estadisticas de Snd-Worlds
Reglas:
- Ascensión Global: Un continente solo se abre si ha sido descubierto.
- Curva XP 30%: Progresión lenta enfocada en exploración.
- XP Dinámica: El nivel del enemigo dicta la recompensa.
- Sistema Anti-Roto: Rendimiento decreciente en estadísticas.
"""

from modulos.integrador import EventBus 

# Límite global del servidor. Se debe actualizar desde el Agente de Mundo.
LIMITE_NIVEL_GLOBAL = 100 

class PersonajeProgresion:
    def __init__(self, nombre: str, raza: str, clase: str):
        self.nombre = nombre
        self.nivel = 1
        self.experiencia = 0
        self.experiencia_siguiente = 100
        self.stats = {"STR": 10, "INT": 10, "AGI": 10, "VIT": 10, "LUK": 10, "DES": 10}
        self.puntos_libres = 0

    def calcular_xp_enemigo(self, nivel_enemigo: int):
        """La XP depende de la diferencia entre el jugador y el enemigo."""
        base_xp = 50
        diferencia = nivel_enemigo - self.nivel
        # Si el enemigo es mucho más fuerte, da bonificación. Si es débil, da menos.
        multiplicador = 1.0 + (diferencia * 0.1)
        return int(base_xp * max(0.1, multiplicador))

    def ganar_experiencia(self, cantidad: int):
        if self.nivel >= LIMITE_NIVEL_GLOBAL: return False 
        
        self.experiencia += cantidad
        while self.experiencia >= self.experiencia_siguiente:
            self.experiencia -= self.experiencia_siguiente
            self.subir_nivel()
        return True

    def subir_nivel(self):
        if self.nivel < LIMITE_NIVEL_GLOBAL:
            self.nivel += 1
            self.puntos_libres += 5
            # Curva de dificultad del 30%
            self.experiencia_siguiente = int(self.experiencia_siguiente * 1.30)
            EventBus.emit("LEVEL_UP", {"jugador": self.nombre, "nivel": self.nivel})

    def asignar_puntos(self, estadistica: str, cantidad: int):
        est = estadistica.upper()
        # --- SISTEMA ANTI-ROTO: RENDIMIENTO DECRECIENTE ---
        # Si una stat ya es el doble que el promedio, requiere 2 puntos en lugar de 1
        promedio = sum(self.stats.values()) / 6
        if self.stats[est] > (promedio * 1.5):
            coste_real = cantidad * 2
        else:
            coste_real = cantidad
            
        if self.puntos_libres >= coste_real:
            self.stats[est] += cantidad
            self.puntos_libres -= coste_real
            return True, "Puntos asignados con ajuste de maestría."
        return False, "Fondos de puntos insuficientes."

    def usar_pergamino_reespecializacion(self, tiene_pergamino: bool, billetera: object):
        # Mantenemos el coste de 100 Platino fijo
        if tiene_pergamino and billetera.retirar_cobre(100_000_000_00, "Reseteo"):
            self.stats = {k: 10 for k in self.stats}
            self.puntos_libres = ((self.nivel - 1) * 5)
            return True, "Stats reseteadas."
        return False, "Operación fallida."
