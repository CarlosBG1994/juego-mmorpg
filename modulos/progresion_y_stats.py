"""
Modulo: Progresion y Estadisticas de Snd-Worlds
Reglas:
- Nivel 1 a 100 inicial (Continente Primordial) ampliable hasta 300 por continentes.
- Progresión: +5 puntos libres por nivel y +10 HP maximo automatico por nivel.
- Curva de XP: 30% sostenida para priorizar exploracion.
- Reespecializacion permanente: Requiere Pergamino de Reespecializacion y 100 Platino.
- Stats Derivadas: Interdependencia total entre atributos (STR, INT, AGI, VIT, LUK, DES).
- Sistema de Titulos: Gestionado por el Agente de Titulos (desacoplado de Historia).
"""

from modulos.integrador import EventBus

# Limite global (Actualizado por el Agente de Mundo segun se descubran continentes)
LIMITE_NIVEL_GLOBAL = 100

# Coste fijo del pergamino de reespecializacion en cobre (100 Platino = 10,000,000,000 cobre)
COSTE_REESPECIALIZACION_COBRE = 10_000_000_000

# Registro maestro administrado exclusivamente por el Agente de Titulos
BONOS_DE_TITULO_GLOBALES = {
    # El Agente de Titulos inyecta aqui sus bonos. Ej: "Matadragones": {"STR": 0.05, "VIT": 0.02}
}


class PersonajeProgresion:
    def __init__(self, nombre: str, raza: str, clase: str, subforma: str = None):
        self.nombre = nombre
        self.raza = raza
        self.clase = clase
        self.subforma = subforma
        self.nivel = 1
        self.experiencia = 0
        self.experiencia_siguiente = 100
        self.hp_max = 100
        self.hp_actual = 100
        self.stats = {"STR": 10, "INT": 10, "AGI": 10, "VIT": 10, "LUK": 10, "DES": 10}
        self.puntos_libres = 0
        self.kills_en_zona = 0
        self.titulos_activos = []  # Lista administrada por el Agente de Titulos

    def registrar_titulo_agente(self, id_titulo: str, bonos_dict: dict = None) -> bool:
        """Metodo de entrada para que el Agente de Titulos otorgue un titulo al personaje."""
        if id_titulo not in self.titulos_activos:
            self.titulos_activos.append(id_titulo)
            if bonos_dict:
                BONOS_DE_TITULO_GLOBALES[id_titulo] = bonos_dict
            EventBus.emit("TITULO_ASIGNADO", {"jugador": self.nombre, "titulo": id_titulo})
            return True
        return False

    def obtener_bono_titulo(self) -> dict:
        """Consulta los bonos provistos por el Agente de Titulos para las stats derivadas."""
        total_bono = {"STR": 0, "INT": 0, "AGI": 0, "VIT": 0, "LUK": 0, "DES": 0}
        for titulo in self.titulos_activos:
            bonos = BONOS_DE_TITULO_GLOBALES.get(titulo, {})
            for stat, valor in bonos.items():
                if stat in total_bono:
                    total_bono[stat] += valor
        return total_bono

    def obtener_eficiencia_clase(self) -> dict:
        """Bono natural cultural/arquetipico de la clase."""
        eficiencia = {"STR": 1.0, "INT": 1.0, "AGI": 1.0, "VIT": 1.0, "LUK": 1.0, "DES": 1.0}
        if self.clase in ["Caballero", "Púgil", "Luchador de Puño de Hierro (Púgil)", "Monje del Viento (Púgil)"]:
            eficiencia["STR"] += 0.05
        if self.clase in ["Mago de Batalla", "Invocador"]:
            eficiencia["INT"] += 0.05
        return eficiencia

    def obtener_stats_derivadas(self) -> dict:
        """Calcula las estadisticas finales combinando Base, Eficiencia de Clase y Titulos."""
        b = self.obtener_bono_titulo()
        c = self.obtener_eficiencia_clase()

        final = {k: v * c.get(k, 1.0) + (v * b.get(k, 0)) for k, v in self.stats.items()}

        return {
            "Daño_Fisico": final["STR"] * 2,
            "Defensa": (final["VIT"] * 1.5) + (final["STR"] * 0.5),
            "Poder_Magico": final["INT"] * 2,
            "Precision": (final["DES"] * 2) + (final["AGI"] * 0.5),
            "Evasion": (final["AGI"] * 1.2) + (final["LUK"] * 0.3),
            "Critico": (final["LUK"] * 0.5) + (final["DES"] * 0.2)
        }

    def calcular_xp_enemigo(self, nivel_enemigo: int) -> int:
        """Calculo dinamico de XP segun la brecha de nivel frente al monstruo."""
        base_xp = 50
        diferencia = nivel_enemigo - self.nivel
        multiplicador = 1.0 + (diferencia * 0.15)
        return int(base_xp * max(0.1, multiplicador))

    def ganar_experiencia(self, cantidad: int, zona_id: str = "") -> bool:
        """Anade experiencia aplicando control de estancia prolongada en zona y emite evento a UI."""
        if self.nivel >= LIMITE_NIVEL_GLOBAL:
            return False

        self.kills_en_zona += 1
        factor_zona = 0.8 if self.kills_en_zona > 50 else 1.0
        xp_final = int(cantidad * factor_zona)

        self.experiencia += xp_final
        EventBus.emit("XP_UPDATE", {
            "jugador": self.nombre,
            "xp_actual": self.experiencia,
            "xp_requerida": self.experiencia_siguiente
        })

        while self.experiencia >= self.experiencia_siguiente and self.nivel < LIMITE_NIVEL_GLOBAL:
            self.experiencia -= self.experiencia_siguiente
            self.subir_nivel()
        return True

    def subir_nivel(self):
        """Aumenta nivel, +5 puntos libres, +10 HP maximo y actualiza la curva al 30%."""
        self.nivel += 1
        self.puntos_libres += 5
        self.hp_max += 10
        self.experiencia_siguiente = int(self.experiencia_siguiente * 1.30)

        # Emite evento para que el Agente de Titulos y la interfaz reaccionen
        EventBus.emit("LEVEL_UP", {"jugador": self.nombre, "nivel": self.nivel})

    def asignar_puntos(self, estadistica: str, cantidad: int) -> tuple[bool, str]:
        """Asignacion libre de atributos por el jugador sin penalizaciones artificiales."""
        est = estadistica.upper()
        if est in self.stats and 0 < cantidad <= self.puntos_libres:
            self.stats[est] += cantidad
            self.puntos_libres -= cantidad
            return True, f"{cantidad} puntos asignados a {est}."
        return False, "Error: Puntos insuficientes o estadistica invalida."

    def usar_pergamino_reespecializacion(self, tiene_pergamino: bool, billetera: object) -> tuple[bool, str]:
        """
        Reseteo total de estadisticas a sus valores base.
        Requiere el objeto Pergamino y el pago fijo de 100 Platino (10,000,000,000 de cobre).
        """
        if not tiene_pergamino:
            return False, "Operacion rechazada: Se requiere el Pergamino de Reespecializacion."

        if not billetera.retirar_cobre(COSTE_REESPECIALIZACION_COBRE, "Reespecializacion Total"):
            return False, "Fondos insuficientes: Se requieren 100 Platino."

        total_puntos_invertidos = sum(self.stats.values()) - 60
        self.stats = {"STR": 10, "INT": 10, "AGI": 10, "VIT": 10, "LUK": 10, "DES": 10}
        self.puntos_libres += total_puntos_invertidos
        return True, f"Reespecializacion completada. Se han devuelto {total_puntos_invertidos} puntos libres."

    def puede_equipar_equipo(self, nivel_requerido: int) -> bool:
        """Valida que el jugador cumpla con el nivel necesario para equipar armaduras o armas."""
        return self.nivel >= nivel_requerido
