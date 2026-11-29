"""
Modulo: Mundo y PvE de Snd-Worlds
Gestiona los reinos, geografía, NPCs, sistemas de oficios (talleres) y PvE.
"""

# Sistema de Oficios y Talleres por Reino
TALLERES_POR_REINO = {
    "Reino Humano": ["Forja Real", "Laboratorio de Alquimia", "Taller de Cuero y Telas", "Inscripción de Pergaminos"],
    "Reino Elfo": ["Jardín de Infusión Arcana", "Taller de Cristalería Mágica", "Artesanía de Madera Etérea"],
    "Reino Enano": ["Forja de Magma", "Taller de Ingeniería Rúnica", "Taller de Gemología", "Cantería de Precisión"],
    "Reino Hombre Bestia": ["Taller de Curtido de Pieles", "Forja de Hueso y Acero", "Herbolaria Ancestral"]
}

# ESTRUCTURA URBANA DETALLADA POR RAZA (Calles, Plazas, Tiendas, NPCs y Castillos)
ESTRUCTURA_URBANA_REINOS = {
    "Reino Humano": {
        "capital": "Fortaleza Solar",
        "descripcion_arquitectura": "Arquitectura medieval clásica de piedra caliza blanca y tejados a dos aguas de teja roja. Calles empedradas laberínticas, amplias plazas del mercado y callejones ocultos.",
        "distritos_y_calles": ["Calle del Sol", "Avenida de los Caballeros", "Callejón del Gato Negro", "Plaza del Comerciante"],
        "pueblos_y_puertos": ["Puerto del Rey (Muelle de piedra y barcos de madera)", "Villa Hierro (Pueblo minero rústico)"],
        "castillo_central": {
            "nombre": "Castillo de Aurelius",
            "niveles": 5,
            "habitantes": ["Rey Aurelius", Reina y Príncipes", "Guardias Reales de Élite", "Capitán de la Guardia"],
            "descripcion": "Imponente fortaleza de piedra con torres vigía, estandartes dorados, salones del trono y mazmorras reales."
        },
        "npcs_movimiento": ["Ciudadanos paseando", "Comerciantes pregonando", "Guardias patrullando", "Niños jugando en las plazas"]
    },
    "Reino Elfo": {
        "capital": "Arbol Corazon de Sylva",
        "descripcion_arquitectura": "Arquitectura orgánica y etérea construida sobre árboles milenarios y cristal viviente. Plataformas colgantes unidas por puentes de luz y pasarelas de madera elfa.",
        "distritos_y_calles": ["Sendero de la Hoja", "Avenida de los Susurros", "Plaza de la Aurora", "Callejón de la Luna"],
        "pueblos_y_puertos": ["Refugio de la Hoja", "Puerto Fluvial de Sylva (Embarcaderos de madera flotante)"],
        "castillo_central": {
            "nombre": "Palacio de Cristal Élfico",
            "niveles": 4,
            "habitantes": ["Gran Rey Thalor’en", "Familia Real Élfica", "Centinelas del Bosque", "Magos de la Corte"],
            "descripcion": "Estructura translúcida esculpida en la copa del árbol madre, con cúpulas de cristal que refractan la luz del sol."
        },
        "npcs_movimiento": ["Elfos caminantes", "Druidas recolectores", "Centinelas ágiles", "Músicos errantes"]
    },
    "Reino Enano": {
        "capital": "Forja Profunda de Kar-Drak",
        "descripcion_arquitectura": "Arquitectura monumental tallada directamente en la roca viva de la montaña. Grandes arcos de granito, pilares de hierro rúnico e iluminación cálida de canales de magma.",
        "distritos_y_calles": ["Avenida del Yunque", "Calle de la Roca Eterna", "Plaza del Trueno", "Túneles del Bronce"],
        "pueblos_y_puertos": ["Yunque de Piedra", "Puerto Subterráneo de Kar-Drak (Muelles en lagos de lava templada)"],
        "castillo_central": {
            "nombre": "Ciudadela Forjaeterna",
            "niveles": 6,
            "habitantes": ["Rey Bramir Peñahonda", "Clan Real de los Canterinos", "Guardias de Asedio Rúnico", "Herreros Reales"],
            "descripcion": "Fortaleza inexpugnable bajo la montaña, con puertas de acero de diez metros, estatuas de piedra gigantes y salones del tesoro."
        },
        "npcs_movimiento": ["Enanos mineros", "Herreros martillando", "Guerreros barbudos", "Mercaderes de gemas"]
    },
    "Reino Hombre Bestia": {
        "capital": "Bastion Primordial de los Clanes",
        "descripcion_arquitectura": "Arquitectura nómada y tribal. Cabañas circulares de madera robusta y cuero de bestias curtido, grandes hogueras comunales y tótems tallados a mano en las esquinas.",
        "distritos_y_calles": ["Camino de la Manada", "Sendero del Colmillo", "Plaza del Gran Fuego", "Callejón de las Huellas"],
        "pueblos_y_puertos": ["Claro del Rugido", "Puerto de la Ribera (Muelles rústicos de troncos atados)"],
        "castillo_central": {
            "nombre": "Fortaleza de Kaelen",
            "niveles": 3,
            "habitantes": ["Gran Jefe Kaelen Garraferoz", "Consejo de Chamanes", "Guerreros Frenéticos", "Guardianes de la Manada"],
            "descripcion": "Estructura fortificada sobre una colina escarpada hecha con piedra tosca, huesos de criaturas colosales y estandartes de pieles."
        },
        "npcs_movimiento": ["Guerreros entrenando", "Cazadores con presas", "Chamanes meditando", "Jóvenes bestias corriendo"]
    }
}

REINOS_DETALLADOS = {
    "Reino Humano": {
        "extension_km2": 250_000,
        "talleres": TALLERES_POR_REINO["Reino Humano"],
        "puntos_interes": ["Gremio de Caballeros", "Mercado Central", "Taberna del Viajero"],
        "npcs_activos": ["Maestro Artesano Bram", "Comerciante Silas", "Guardia de Ciudad"],
        "arquitectura": ESTRUCTURA_URBANA_REINOS["Reino Humano"]["descripcion_arquitectura"]
    },
    "Reino Elfo": {
        "extension_km2": 250_000,
        "talleres": TALLERES_POR_REINO["Reino Elfo"],
        "puntos_interes": ["Biblioteca Arcana", "Santuario del Viento", "Gremio de Exploradores"],
        "npcs_activos": ["Druida Lyra", "Sabia Thalía", "Elfa del Viento"],
        "arquitectura": ESTRUCTURA_URBANA_REINOS["Reino Elfo"]["descripcion_arquitectura"]
    },
    "Reino Enano": {
        "extension_km2": 250_000,
        "talleres": TALLERES_POR_REINO["Reino Enano"],
        "puntos_interes": ["Gran Forja de Runas", "Banco de Oro", "Túneles de Entrenamiento"],
        "npcs_activos": ["Maestro Durnik", "Sabio Rúnico", "Guardia de Piedra"],
        "arquitectura": ESTRUCTURA_URBANA_REINOS["Reino Enano"]["descripcion_arquitectura"]
    },
    "Reino Hombre Bestia": {
        "extension_km2": 250_000,
        "talleres": TALLERES_POR_REINO["Reino Hombre Bestia"],
        "puntos_interes": ["Arena de Combate", "Chamán de las Tribus", "Mercado de Pieles"],
        "npcs_activos": ["Chamán Garra", "Cazador de Manada", "Guerrero Frenético"],
        "arquitectura": ESTRUCTURA_URBANA_REINOS["Reino Hombre Bestia"]["descripcion_arquitectura"]
    }
}

# Geografía Dinámica y Jefes
GEOGRAFIA_DETALLADA = {
    "Entornos": ["Montañas escarpadas", "Bosques de éter", "Caminos rúnicos"],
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
        self.respawn_jefe = 18 # Minutos
        self.npcs_eventos = ["Guía de Mazmorra", "Comerciante de Suministros"]

    def derrotar_jefe(self):
        return f"¡{self.jefe_final} derrotado! Respawn en {self.respawn_jefe} min."

def obtener_escena_jugador(posicion_x, posicion_y):
    return {"entidades": "Renderizado de alta definición con NPCs y talleres activos"}
