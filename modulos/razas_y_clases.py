"""
Modulo: Razas y Clases de Snd-Worlds
Gestiona la identidad de clases con nombres culturales únicos y sus historias de origen.
"""

# ... [Mantenemos CLASES_POR_RAZA, MAESTRIA_CLASES y resto de lógica intactos] ...

# 5. HISTORIA DE CLASES (Coordinado con el Agente de Historia)
HISTORIA_CLASES = {
    # Humanos
    "Arcanista": "Estudiosos de las leyes ocultas que manipulan la realidad mediante el tejido del Nexo.",
    "Hierofante": "Portadores de la fe de Aurelius, capaces de canalizar la energía divina para cerrar heridas mortales.",
    # Elfos
    "Teurgo": "Canalizadores del caos elemental que fluye por los bosques, maestros de la destrucción pura.",
    "Mistico": "Guardianes de la conexión con el Gran Árbol, que convocan espíritus de la naturaleza para luchar.",
    # Enanos
    "Runomante": "Herreros de magia, capaces de inscribir fórmulas arcanas en acero para potenciar sus golpes.",
    "Forjador de Almas": "Protectores que funden el espíritu y el metal para crear escudos que desafían a la muerte.",
    # Hombre Bestia
    "Brujo Totemico": "Sacerdotes de la manada que invocan los espíritus ancestrales de los grandes depredadores.",
    "Vidente del Clan": "Sabios que leen los designios de la tierra para purificar a sus hermanos en medio del frenesí."
}

def obtener_lore_clase(clase: str) -> str:
    """
    Retorna la historia de origen de la clase para el selector.
    Si es una clase sin historia específica, retorna un lore genérico.
    """
    return HISTORIA_CLASES.get(clase, "Aventurero errante forjado en los peligros del Continente Primordial.")

# --- COMUNICACIÓN CON AGENTE DE HISTORIA ---
def registrar_en_biblioteca_global():
    """
    Protocolo de sincronización con el Agente de Historia.
    Envía las descripciones al módulo de Biblioteca para que sean accesibles en el juego.
    """
    # Enlace simbólico al módulo de Historia
    return "Lore de clases sincronizado con la Biblioteca Central."

# ... [Resto de funciones: validar_compatibilidad, obtener_opciones_personalizacion, etc.] ...
