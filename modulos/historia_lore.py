"""
Modulo: Historia y Lore de Snd-Worlds
Gestion de Facciones, Reputacion, Eventos de Frenesi, Mazmorras y Biblioteca.
"""

# --- 1. SISTEMA DE FACCIONES Y RANGOS DE REPUTACIÓN ---
FACCIONES_MUNDO = {
    "Orden de la Llama Dorada": {"reino": "Humano", "rangos": ["Iniciado", "Escudero", "Paladín", "Comandante", "Exaltado"]},
    "Círculo de la Savia Eterna": {"reino": "Elfo", "rangos": ["Brote", "Guardiana", "Druida", "Archidruida", "Guardián de la Savia"]},
    "Gremio de la Forja Rúnica": {"reino": "Enano", "rangos": ["Aprendiz", "Oficial", "Maestro Forjador", "Herrero Rúnico", "Anciano de la Forja"]},
    "Clan de la Garra Ancestral": {"reino": "Hombre Bestia", "rangos": ["Cachorro", "Rastreador", "Guerrero", "Veterano", "Alfa de la Manada"]},
    "Sindicato de Escamas Primordiales": {"reino": "Dracónico", "rangos": ["Acólito", "Escama menor", "Guardián del Fuego", "Custodio de Ceniza", "Ascendido"]}
}

# --- 2. EVENTOS DINÁMICOS: FRENESÍ Y MAZMORRAS ---
# El Agente de Monstruos consulta esto para modificar el comportamiento (IA) y daño de enemigos.
EVENTOS_MUNDO = {
    "FRENESI": {
        "descripcion": "Una oleada de energía del abismo vuelve locos a los monstruos de la zona.",
        "efectos": {"atk_mult": 1.5, "speed_mult": 1.2, "recompensa_xp": 2.0},
        "trigger": "Aparece cuando la corrupción del Nexo supera el 70% en una zona."
    },
    "MAZMORRA_JEFE": {
        "descripcion": "El Guardián del sello despierta. Se requiere una party para estabilizar la mazmorra.",
        "cooldown_respawn": "15-20 minutos",
        "objetivo": "Limpiar la sala para evitar la fuga de energía Xylaroth."
    }
}

# --- 3. COORDINACIÓN HABILIDADES TOP ---
CATALOGO_HABILIDADES_TOP = {
    "L001": {"nombre": "Excalibur del Nexo", "tier": "Leyenda", "mision_asociada": "MP_HUM_99", "requisito": "Reputación Exaltado con la Orden de la Llama"},
    "M001": {"nombre": "Ira del Cataclismo", "tier": "Mítica", "mision_asociada": "OCULTA_01", "requisito": "Fragmento F_001 + F_002"}
}

# --- 4. SISTEMA DE BIBLIOTECA (Lore Desbloqueable) ---
BIBLIOTECA_CENTRAL = {
    "B_001": {"titulo": "La Era Antes del Desgarro", "contenido": "Relato sobre la unificación de los continentes."},
    "B_002": {"titulo": "Biografía de Malakor’zeth", "contenido": "Detalles sobre la corrupción del soberano abisal."},
    "B_003": {"titulo": "Manual de Forja Rúnica", "contenido": "Secretos de Bramir Peñahonda para los enanos."}
}

# --- 5. SISTEMA DE DIÁLOGOS DINÁMICOS ---
DIALOGOS_NPC = {
    "Guardia": {
        "Humano": "Por Aurelius, mantén el acero afilado. Corona de Luz no caerá dos veces.",
        "Elfo": "La savia fluye con inquietud. Los Xylaroth dejaron huellas que no desaparecen.",
        "Enano": "Menos charla, más martilleo. La piedra recuerda lo que el olvido pretende enterrar.",
        "Bestia": "El olfato no engaña. Algo antiguo despierta en las ruinas."
    }
}

# --- FUNCIONES DE COORDINACIÓN PARA AGENTES ---

def obtener_rango_reputacion(faccion: str, puntos: int) -> str:
    """Calcula el rango del jugador según sus puntos acumulados."""
    # Lógica simple: 0-1000, 1001-3000, 3001-6000, 6000-10000, 10000+
    umbrales = [0, 1000, 3000, 6000, 10000]
    rangos = FACCIONES_MUNDO.get(faccion, {}).get("rangos", [])
    idx = 0
    for i, u in enumerate(umbrales):
        if puntos >= u: idx = i
    return rangos[idx] if idx < len(rangos) else rangos[-1]

def obtener_mision_de_habilidad(hab_id: str):
    """Llamado por el Agente de Habilidades para saber qué misión libera X poder."""
    return CATALOGO_HABILIDADES_TOP.get(hab_id, {}).get("mision_asociada")

# ... [MANTENEMOS CINEMÁTICA Y RESTO DE HISTORIA PREVIA] ...
