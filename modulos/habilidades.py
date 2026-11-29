# --- MÓDULO: HABILIDADES (GESTIÓN DINÁMICA DE TIEMPOS) ---

# Regla Maestra:
# A mayor Tier, mayor CD. A mayor potencia (ej: [AOE] vs [EXEC]), mayor CAST.

def calcular_tiempos_dinamicos(habilidad_info):
    """Genera tiempos según el Tier y el Tag de la habilidad."""
    tier = habilidad_info["tier"]
    tag = habilidad_info["desc"].split("]")[0].replace("[", "")
    
    tiempos = {
        "VI": {"cd": 3, "cast": 0},
        "IV": {"cd": 8, "cast": 0.5},
        "II": {"cd": 30, "cast": 1},
        "I":  {"cd": 120, "cast": 3},
        "E":  {"cd": 300, "cast": 5}
    }
    
    # Penalización adicional por tags de alto impacto
    penalizacion = {"AOE": 1.2, "EXEC": 1.1, "HEAL": 1.0, "BUFF": 0.8}
    
    cd_base = tiempos[tier]["cd"] * penalizacion.get(tag, 1.0)
    cast_base = tiempos[tier]["cast"] * (1.5 if tag == "AOE" else 1.0)
    
    return int(cd_base), round(cast_base, 1)

# Aplicación al catálogo:
CATALOGO_COMPLETO = {
    "C001": {"nombre": "Golpe de Hierro", "tier": "VI", "stat": "STR", "desc": "[EXEC] 100% STR."},
    "L001": {"nombre": "Susurro del Viento", "tier": "II", "stat": "AGI", "desc": "[BUFF] Invisibilidad 6s."},
    "M001": {"nombre": "Ira del Cataclismo", "tier": "I", "stat": "STR", "desc": "[AOE] 300% STR, derribo."},
    "E001": {"nombre": "Excalibur del Nexo", "tier": "E", "stat": "STR", "desc": "[EXEC] 400% STR, Ejecución."}
}

# Inyección automática de tiempos
for h_id in CATALOGO_COMPLETO:
    cd, cast = calcular_tiempos_dinamicos(CATALOGO_COMPLETO[h_id])
    CATALOGO_COMPLETO[h_id].update({"cd": cd, "cast": cast})

def validar_ejecucion(jugador, habilidad_id):
    hab = CATALOGO_COMPLETO.get(habilidad_id)
    # El sistema ahora verifica si el jugador está en movimiento para interrumpir el CAST
    if jugador.en_movimiento and hab["cast"] > 0:
        return False, "¡No puedes lanzar esto en movimiento!"
    if jugador.esta_en_cooldown(habilidad_id):
        return False, "Habilidad no lista."
    return True, "Ejecución autorizada."
