"""
Modulo: Historia y Lore de Snd-Worlds
Sistema completo de: Crónicas, Facciones, Rangos, Eventos de Frenesí,
Biblioteca, Misiones, Tablas de Drop y Bitácora de Eventos Globales.
"""
import time

# --- 1. BITÁCORA DE CRÓNICAS DEL SERVIDOR ---
# Registro histórico de los grandes logros del servidor.
BITACORA_HISTORICA = [] 

def registrar_evento_historico(titulo: str, descripcion: str, jugador: str):
    evento = {
        "ts": time.time(),
        "titulo": titulo,
        "descripcion": descripcion,
        "protagonista": jugador
    }
    BITACORA_HISTORICA.append(evento)
    return f"Evento registrado en la Crónica: {titulo}"

def obtener_ultimos_eventos(n: int = 5):
    """Permite a los NPCs narrar eventos recientes a los jugadores."""
    return BITACORA_HISTORICA[-n:]

# --- 2. SISTEMA DE FACCIONES Y RANGOS ---
FACCIONES_MUNDO = {
    "Orden de la Llama Dorada": {"reino": "Humano", "rangos": ["Iniciado", "Escudero", "Paladín", "Comandante", "Exaltado"]},
    "Círculo de la Savia Eterna": {"reino": "Elfo", "rangos": ["Brote", "Guardiana", "Druida", "Archidruida", "Guardián de la Savia"]},
    "Gremio de la Forja Rúnica": {"reino": "Enano", "rangos": ["Aprendiz", "Oficial", "Maestro Forjador", "Herrero Rúnico", "Anciano de la Forja"]},
    "Clan de la Garra Ancestral": {"reino": "Hombre Bestia", "rangos": ["Cachorro", "Rastreador", "Guerrero", "Veterano", "Alfa de la Manada"]},
    "Sindicato de Escamas Primordiales": {"reino": "Dracónico", "rangos": ["Acólito", "Escama menor", "Guardián del Fuego", "Custodio de Ceniza", "Ascendido"]}
}

# --- 3. EVENTOS DE MUNDO Y TABLAS DE BOTÍN ---
EVENTOS_MUNDO = {
    "FRENESI": {"desc": "Corrupción en aumento, enemigos potenciados.", "multiplicadores": {"XP": 2.0, "ATK": 1.5}},
    "MAZMORRA_JEFE": {"cooldown": "20 min", "objetivo": "Estabilizar el sello Xylaroth"}
}

DROPS_JEFES_MAZMORRA = {
    "Zonas_Bajas_1_15": {"prob_leg": 0.01, "especial": ["Anillo del Guardia Caído"]},
    "Zonas_Intermedias_46_60": {"prob_leg": 0.05, "especial": ["Espada Rúnica del Desterrado"]},
    "Zonas_Top_86_100": {"prob_leg": 0.15, "especial": ["Excalibur del Nexo"]}
}

# --- 4. MAPA NARRATIVO Y MISIONES ---
MAPA_NARRATIVO_MISIONES = {
    "Principal": {"origen": "Estatuas Heroicas", "ruta": "Capital -> Centro del Continente"},
    "Secundaria": {"origen": "Tablones de Gremio", "temas": "Tareas de facción y escolta"},
    "Oculta": {"origen": "Fragmentos de Memoria", "temas": "La verdad del Gran Cataclismo"}
}

# --- 5. LOGROS HISTÓRICOS ---
LOGROS_HISTORICOS = {
    "HISTORIADOR_REAL": {"titulo": "Sabio de la Era Antigua", "requisito": "Leer 4 estatuas"},
    "EXPLORADOR_DEL_ABISMO": {"titulo": "Caminante de la Fractura", "requisito": "Visitar 8 zonas"}
}

# --- 6. FUNCIONES DE COORDINACIÓN DE SISTEMA ---
def obtener_rango_reputacion(faccion: str, puntos: int) -> str:
    umbrales = [0, 1000, 3000, 6000, 10000]
    rangos = FACCIONES_MUNDO.get(faccion, {}).get("rangos", [])
    idx = sum(1 for u in umbrales if puntos >= u) - 1
    return rangos[min(idx, len(rangos)-1)]

def consultar_drop_mazmorra(zona: str):
    return DROPS_JEFES_MAZMORRA.get(zona, {})

# [MANTENEMOS: CINEMATICA_INICIAL, HISTORIA_RAZAS, PROLOGOS, BIBLIOTECA, DIALOGOS]
