"""
Modulo: Mundo y PvE de Snd-Worlds
Gestiona los 4 reinos, biomas específicos, ciudades vivas y detalles geográficos.
"""

# Sistema de Oficios y Talleres por Reino
TALLERES_POR_REINO = {
    "Reino Humano": ["Forja Real", "Laboratorio de Alquimia", "Taller de Cuero y Telas", "Inscripción de Pergaminos"],
    "Reino Elfo": ["Jardín de Infusión Arcana", "Taller de Cristalería Mágica", "Artesanía de Madera Etérea"],
    "Reino Enano": ["Forja de Magma", "Taller de Ingeniería Rúnica", "Taller de Gemología", "Cantería de Precisión"],
    "Reino Hombre Bestia": ["Taller de Curtido de Pieles", "Forja de Hueso y Acero", "Herbolaria Ancestral"]
}

# ESTRUCTURA URBANA Y BIOMAS POR RAZA
ESTRUCTURA_URBANA_REINOS = {
    "Reino Humano": {
        "entorno": "Planicies fértiles y colinas onduladas",
        "capital": "Fortaleza Solar",
        "descripcion_arquitectura": "Arquitectura medieval clásica de piedra caliza. Calles empedradas, plazas de mercado y edificios con tejados a dos aguas.",
        "distritos_y_calles": ["Calle del Sol", "Avenida de los Caballeros", "Plaza del Comerciante"],
        "castillo_central": {"nombre": "Castillo de Aurelius", "niveles": 5, "habitantes": ["Rey Aurelius", "Familia Real", "Guardias de Élite"]},
        "npcs_movimiento": ["Comerciantes", "Guardias patrullando", "Niños jugando"]
    },
    "Reino Elfo": {
        "entorno": "Bosques milenarios y praderas de hierba de éter",
        "capital": "Arbol Corazon de Sylva",
        "descripcion_arquitectura": "Arquitectura orgánica integrada en árboles gigantes. Plataformas colgantes y puentes de luz entre la vegetación.",
        "distritos_y_calles": ["Sendero de la Hoja", "Avenida de los Susurros", "Plaza de la Aurora"],
        "castillo_central": {"nombre": "Palacio de Cristal Élfico", "niveles": 4, "habitantes": ["Gran Rey Thalor’en", "Magos de la Corte"]},
        "npcs_movimiento": ["Druidas recolectores", "Centinelas ágiles", "Músicos errantes"]
    },
    "Reino Enano": {
        "entorno": "Montañas escarpadas y picos nevados con túneles profundos",
        "capital": "Forja Profunda de Kar-Drak",
        "descripcion_arquitectura": "Arquitectura monumental tallada en roca viva. Grandes arcos de granito, pilares de hierro rúnico e iluminación de magma.",
        "distritos_y_calles": ["Avenida del Yunque", "Calle de la Roca Eterna", "Plaza del Trueno"],
        "castillo_central": {"nombre": "Ciudadela Forjaeterna", "niveles": 6, "habitantes": ["Rey Bramir Peñahonda", "Herreros Reales"]},
        "npcs_movimiento": ["Mineros", "Herreros martillando", "Guerreros barbudos"]
    },
    "Reino Hombre Bestia": {
        "entorno": "Zonas áridas, cañones rocosos y oasis con vegetación salvaje",
        "capital": "Bastion Primordial de los Clanes",
        "descripcion_arquitectura": "Arquitectura tribal nómada. Cabañas circulares de madera robusta, cuero, tótems tallados y grandes hogueras comunales.",
        "distritos_y_calles": ["Camino de la Manada", "Sendero del Colmillo", "Plaza del Gran Fuego"],
        "castillo_central": {"nombre": "Fortaleza de Kaelen", "niveles": 3, "habitantes": ["Gran Jefe Kaelen", "Consejo de Chamanes"]},
        "npcs_movimiento": ["Cazadores con presas", "Guerreros entrenando", "Chamanes"]
    }
}

# Geografía Dinámica y Jefes
GEOGRAFIA_DETALLADA = {
    "Zonas_Neutrales_Nexo": {
        "extension_km2": 500_000,
        "descripcion": "Corazón del mapa donde convergen los 4 biomas, terreno inestable y ruinas antiguas."
    },
    "Monstruos_y_Jefes": {
        "Zonas_Bajas": {"monstruos": ["Slimes", "Lobos"], "jefes": ["Jefe de Banda Local"]},
        "Zonas_Altas": {"monstruos": ["Centinelas", "Dragones"], "jefes": ["Ecos de Malakor'zeth"]}
    }
}

class Mazmorra:
    def __init__(self, nombre: str, nivel_recomendado: int, zona: str, jefe_final: str):
        self.nombre = nombre
        self.nivel_recomendado = nivel_recomendado
        self.zona = zona
        self.jefe_final = jefe_final
        self.respawn_jefe = 18 
        self.npcs_eventos = ["Guía de Mazmorra", "Comerciante de Suministros"]

    def derrotar_jefe(self):
        return f"¡{self.jefe_final} derrotado! Respawn en {self.respawn_jefe} min."

def obtener_escena_jugador(posicion_x, posicion_y):
    return {"entidades": "Renderizado de alta definición con NPCs y entornos dinámicos"}
