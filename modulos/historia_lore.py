"""
Modulo: Historia y Lore de Snd-Worlds
Contiene toda la cronica, reinos, estatuas, misiones y el sistema de Fragmentos de Memoria.
"""

# ... [MANTENEMOS TODO EL CONTENIDO PREVIO: LORE_INTRODUCCION, CINEMATICA, HISTORIA_RAZAS, etc.] ...

# --- NUEVO: SISTEMA DE MISIONES OCULTAS Y FRAGMENTOS DE MEMORIA ---
# Este sistema permite que el Agente de Misiones cree misiones ocultas 
# basadas en el conocimiento acumulado del jugador.

MEMORIA_MUNDIAL = {
    "FRAGMENTOS": {
        "F_001": {"nombre": "Ceniza de Malakor’zeth", "origen": "Zona 86-100", "pista": "El eco de un rey caído."},
        "F_002": {"nombre": "Diario de Bramir", "origen": "Ruinas Zona 46-60", "pista": "La forja recuerda su último golpe."},
        "F_003": {"nombre": "Susurro de Thalor’en", "origen": "Árbol de la Aurora", "pista": "La savia revela lo que el viento calla."},
        "F_004": {"nombre": "Garra de Kaelen", "origen": "Claro Ancestral", "pista": "El instinto guía al guerrero hacia la verdad."},
        "F_005": {"nombre": "Sello de Aurelius", "origen": "Corona de Luz", "pista": "La justicia es el sello que sella el abismo."}
    },
    "MISIONES_OCULTAS": {
        "OCULTA_01": {
            "titulo": "La Verdad del Cataclismo",
            "requisito_fragmentos": ["F_001", "F_002"],
            "descripcion": "Al unir la ceniza de Malakor con el diario de Bramir, una visión revela que el Cataclismo no fue accidental, sino un sacrificio orquestado.",
            "recompensa": "Habilidad Legendaria 'Ecos del Pasado'"
        },
        "OCULTA_02": {
            "titulo": "El Heredero de los Héroes",
            "requisito_fragmentos": ["F_003", "F_004", "F_005"],
            "descripcion": "Las tres estatuas responden al unísono. El jugador debe viajar al Umbral del Nexo para reclamar el título de Guardián.",
            "recompensa": "Título Único 'Custodio del Nexum'"
        }
    }
}

# --- COORDINACIÓN FINAL CON AGENTE DE MISIONES ---
def verificar_desbloqueo_oculto(jugador_fragmentos: list):
    """
    Función que el Agente de Misiones llama para ver si un jugador 
    ha reunido los requisitos para activar una misión oculta.
    """
    disponibles = []
    for id_oculta, datos in MEMORIA_MUNDIAL["MISIONES_OCULTAS"].items():
        if all(f in jugador_fragmentos for f in datos["requisito_fragmentos"]):
            disponibles.append(id_oculta)
    return disponibles

# ... [MANTENEMOS EL RESTO DE FUNCIONES DE CONSULTA] ...
