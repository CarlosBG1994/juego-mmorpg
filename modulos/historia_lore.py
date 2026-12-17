"""
Modulo: Historia y Lore de Snd-Worlds
Códice del Mundo en Silencio: Narrativa progresiva y jerarquía de apertura de continentes.
"""

# --- MENSAJE OCULTO: EL CÓDICE DEL MUNDO ---
CODIGO_DE_APERTURA = {
    "fragmento_humano": "La sangre del Alba es la tinta de la traición.",
    "fragmento_elfo": "El viento silba nombres que el bosque enterró.",
    "fragmento_enano": "El martillo que salvó al mundo, lo partió en dos.",
    "fragmento_bestia": "La manada liberada devorará sus propias cadenas.",
    "mensaje_final": "Para abrir las puertas del cielo y el abismo, los pilares de piedra deben caer."
}

# --- ESTRUCTURA DE PROGRESIÓN (Misiones Ocultas necesarias) ---
NARRATIVA_APERTURA_CONTINENTES = {
    "Archipielago_Vientos": {
        "requisito": "Completar la investigación de las 4 Estatuas Heroicas.",
        "pista": "El jugador debe encontrar el 'Canto de las Islas' en las ruinas de la Zona 46-60.",
        "npc_revelador": "El Anciano del Gremio en la zona neutral."
    },
    "Continente_Abisal": {
        "requisito": "Encontrar los 4 fragmentos del Códice.",
        "pista": "La verdad se encuentra donde el artefacto de Malakor fue forjado.",
        "evento": "La caída de la Estatua de Bramir."
    }
}

# --- HISTORIA DETALLADA: LA GUERRA Y EL MENSAJE ---
HISTORIA_CAMPANA = {
    "La Guerra de las Cenizas": (
        "Hace eones, la guerra contra Malakor’zeth no se ganó con heroísmo, sino con un pacto oscuro. "
        "Los cuatro héroes descubrieron que el Ojo del Vacío no podía ser destruido. "
        "Aurelius, Thalor’en, Bramir y Kaelen se convirtieron voluntariamente en los receptores "
        "de la esencia demoníaca, aprisionando el poder de los Xylaroth dentro de sus cuerpos convertidos en piedra. "
        "Las estatuas en cada capital no son monumentos, son sellos vivos."
    ),
    "El Gran Cataclismo": (
        "El mundo no se partió por una explosión, sino por el desgarro de la realidad cuando los héroes "
        "fueron transformados. Cada continente es un fragmento de una prisión mayor, diseñada para que "
        "nunca volviéramos a estar unidos bajo una misma verdad."
    )
}

# --- INTEGRACIÓN CON AGENTE DE MISIONES ---
def obtener_pista_oculta(id_nodo: str):
    """
    El Agente de Misiones consulta este método para dar pistas crípticas
    en lugar de objetivos directos.
    """
    return NARRATIVA_APERTURA_CONTINENTES.get(id_nodo, {}).get("pista")

def verificar_fragmentos(jugador_coleccion: list):
    """Verifica si el jugador tiene los fragmentos necesarios para la verdad."""
    return len(jugador_coleccion) >= 4
