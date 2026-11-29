"""
Modulo: Historia y Lore de Snd-Worlds
Gestion de Facciones, Registro de Habilidades de Alto Tier, Biblioteca y Dialogos.
"""

# --- 1. SISTEMA DE FACCIONES POR REINO (Base para Misiones) ---
# Cada facción tiene su propia agenda y misiones asociadas.
FACCIONES_MUNDO = {
    "Reino Humano": {"nombre": "Orden de la Llama Dorada", "ideologia": "Preservación del orden y reconstrucción."},
    "Reino Elfo": {"nombre": "Círculo de la Savia Eterna", "ideologia": "Restauración del ecosistema arcano."},
    "Reino Enano": {"nombre": "Gremio de la Forja Rúnica", "ideologia": "Ingeniería avanzada y estudio de ruinas."},
    "Reino Hombre Bestia": {"nombre": "Clan de la Garra Ancestral", "ideologia": "Supervivencia del más fuerte y memoria tribal."},
    "Imperio Dracónico": {"nombre": "Sindicato de Escamas Primordiales", "ideologia": "Custodia de los secretos del Fuego."}
}

# --- 2. COORDINACIÓN HABILIDADES LEGENDARIAS/MÍSTICAS (Enlace con Agente de Habilidades) ---
# Se define cuándo y cómo el Agente de Misiones debe disparar estas misiones.
CATALOGO_HABILIDADES_TOP = {
    "L001": {"nombre": "Excalibur del Nexo", "tier": "Leyenda", "mision_asociada": "MP_HUM_99", "requisito": "Reputación 100 con Orden de la Llama"},
    "M001": {"nombre": "Ira del Cataclismo", "tier": "Mítica", "mision_asociada": "OCULTA_01", "requisito": "Fragmento F_001 + F_002"}
}

# --- 3. SISTEMA DE BIBLIOTECA (Lore Desbloqueable) ---
# Los jugadores obtienen fragmentos de historia al realizar misiones o explorar.
BIBLIOTECA_CENTRAL = {
    "B_001": {"titulo": "La Era Antes del Desgarro", "contenido": "Relato sobre la unificación de los continentes."},
    "B_002": {"titulo": "Biografía de Malakor’zeth", "contenido": "Detalles sobre la corrupción del soberano abisal."},
    "B_003": {"titulo": "Manual de Forja Rúnica", "contenido": "Secretos de Bramir Peñahonda para los enanos."}
}

# --- 4. SISTEMA DE DIÁLOGOS DINÁMICOS ---
# El Agente de Misiones consulta esto para decidir qué dirá el NPC basado en el reino.
DIALOGOS_NPC = {
    "Guardia": {
        "Humano": "Por Aurelius, mantén el acero afilado. Corona de Luz no caerá dos veces.",
        "Elfo": "La savia fluye con inquietud. Los Xylaroth dejaron huellas que no desaparecen.",
        "Enano": "Menos charla, más martilleo. La piedra recuerda lo que el olvido pretende enterrar.",
        "Bestia": "El olfato no engaña. Algo antiguo despierta en las ruinas."
    }
}

# --- FUNCIONES DE COORDINACIÓN (Para los otros Agentes) ---
def obtener_mision_de_habilidad(hab_id: str):
    """Llamado por el Agente de Habilidades para saber qué misión libera X poder."""
    return CATALOGO_HABILIDADES_TOP.get(hab_id, {}).get("mision_asociada")

def consultar_biblioteca(fragmento_id: str):
    """Llamado por el sistema de inventario/menú al leer un libro."""
    return BIBLIOTECA_CENTRAL.get(fragmento_id, "Texto ilegible...")

# ... [MANTENEMOS TODO LO PREVIO: CINEMÁTICA, HISTORIA_RAZAS, CRÓNICA, ETC.] ...
