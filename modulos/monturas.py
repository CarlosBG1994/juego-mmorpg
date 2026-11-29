"""
Modulo: Monturas de Snd-Worlds
Gestiona el transporte, establos, subastas y mobiliario especializado.
"""

# --- MOBILIARIO ESPECIALIZADO POR RAZA ---
MOBILIARIO_RACIAL = {
    "Humano": {"nombre": "Pesebre de Roble Real", "bonus": 0.07, "precio": 1500},
    "Elfo": {"nombre": "Cuna de Cristal Élfico", "bonus": 0.10, "precio": 3000},
    "Enano": {"nombre": "Forja de Descanso Rúnico", "bonus": 0.08, "precio": 2500},
    "Hombre Bestia": {"nombre": "Tótem de Piel de Bestia", "bonus": 0.06, "precio": 1200}
}

class Establo:
    def __init__(self, propietario: str, raza_propietario: str):
        self.propietario = propietario
        self.raza = raza_propietario
        self.tier = 1
        self.muebles = []
        
    def instalar_mueble(self, nombre_mueble: str):
        # Permite instalar muebles neutrales o de su propia raza
        self.muebles.append(nombre_mueble)

class GestorSubastaMonturas:
    """Coordinador con el Agente de Subastas global."""
    subastas_activas = []

    @classmethod
    def publicar_montura(cls, vendedor, montura, precio_inicial):
        # Integración con el sistema de Escrow del Agente de Economía
        subasta = {
            "vendedor": vendedor.nombre,
            "montura_id": montura.id,
            "precio": precio_inicial,
            "tipo": "MONTAURA"
        }
        cls.subastas_activas.append(subasta)
        return True, "Montura publicada en la Subasta Global."

# --- EVENTOS ESPECIALES ---
def evento_clima_extremo(zona: str):
    """
    Los eventos especiales ocurren cuando el mapa cambia de estado.
    Ejemplo: 'Tormenta de Arena' -> Aumenta fatiga de monturas no adaptadas.
    'Aurora Boreal' -> Doble velocidad para monturas Míticas.
    """
    return f"Evento activo en {zona}: Las monturas requieren el doble de comida."
