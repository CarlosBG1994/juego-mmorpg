# Modulo: requisitos
"""
Centro de Coordinación Inter-Agentes (CCIA)
Este módulo establece los protocolos de comunicación, notificación de cambios
y propuestas de mejora entre los distintos módulos del sistema Snd-Worlds.
"""

class CoordinadorAgentes:
    def __init__(self):
        self.registro_modulos = {
            "Economia": "modulos/economia_y_comercio.py",
            "Habilidades": "modulos/habilidades.py",
            "Misiones": "modulos/misiones.py",
            "Progresion": "modulos/progresion_y_stats.py",
            "Mundo": "modulos/mundo_y_pve.py",
            "RazasClases": "modulos/razas_y_clases.py",
            "Persistencia": "modulos/persistencia.py",
            "Mascotas": "modulos/mascotas.py",
            "Monturas": "modulos/monturas.py",
            "Monitor": "modulos/monitor_calidad.py",
            "WorldSync": "modulos/world_sync.py"
        }
        # Reglas de Oro para la Economía (Valores en Platino)
        self.precios_objetivo = {"Leyenda": 100, "Mitica": 1000}
        
        # Pesos por clase: Diferenciación de mercado (1.0 = neutral)
        self.pesos_clase = {
            "Clerigo": 1.15, "Paladin": 1.10, "Invocador": 1.05, 
            "Caballero": 1.0, "Mago de Batalla": 1.0, "Pugil": 0.95,
            "Asesino": 0.95, "Explorador": 0.95, "Druida": 1.05
        }
        self.bitacora_cambios = []

    def calcular_precio_sugerido(self, tier: str, nivel: int, clase: str, es_consumible: bool = False):
        """
        Motor de valoración con diferenciación de clase.
        Las materias primas y consumibles son neutrales.
        """
        if tier in self.precios_objetivo:
            return self.precios_objetivo[tier]
        
        if es_consumible:
            return nivel * 10 # Precio plano para pociones/comida
        
        # Multiplicadores de Tier
        multiplicadores = {"VI": 0.5, "V": 1, "IV": 2, "III": 5, "II": 10, "I": 20}
        
        # Cálculo: Nivel * FactorTier * PesoClase
        peso = self.pesos_clase.get(clase, 1.0)
        base = nivel * 10 * multiplicadores.get(tier, 1)
        
        return int(base * peso)

    def detectar_y_reportar_conflictos(self):
        return "Estado: Coordinado con diferenciación de mercado activa."

    def notificar_actualizacion(self, modulo_emisor: str, descripcion_cambio: str):
        self.bitacora_cambios.append({"emisor": modulo_emisor, "cambio": descripcion_cambio})
        return True

coordinador_global = CoordinadorAgentes()

def sincronizar_sistema():
    return coordinador_global.detectar_y_reportar_conflictos()
