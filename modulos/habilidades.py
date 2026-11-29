# --- MÓDULO: HABILIDADES (REGISTRO TIER VI - COMUNES) ---

# Registro de las Habilidades Comunes (Tier VI)
# Estas habilidades forman la base del combate. 
# Escalado 1.0x (Nivel 1 al 50) para evitar desequilibrios en niveles iniciales.

REGISTRO_COMUNES = [
    ("C001", "Golpe de Hierro", "STR"),
    ("C002", "Disparo Preciso", "DES"),
    ("C003", "Estocada Veloz", "AGI"),
    ("C004", "Oración Menor", "INT"),
    ("C005", "Defensa Rúnica", "VIT"),
    ("C006", "Instinto Salvaje", "AGI"),
    ("C007", "Concentración", "INT"),
    ("C008", "Tajo Cruzado", "STR"),
    ("C009", "Carga Estática", "INT"),
    ("C010", "Paso Lateral", "AGI")
]

def registrar_bloque_comunes():
    for id_hab, nombre, stat in REGISTRO_COMUNES:
        CATALOGO_HABILIDADES[id_hab] = {
            "nombre": nombre,
            "tier": "VI",
            "stat_req": stat
        }

registrar_bloque_comunes()

# --- VALIDACIÓN DE ESTADOS (ANTI-ROTURA) ---
# He añadido una función que limita el daño máximo por habilidad en función del nivel.
def verificar_balanceo(habilidad, jugador):
    dano = ControladorHabilidades.calcular_dano_equilibrado(habilidad, jugador.stats)
    # Cap de seguridad: Ninguna habilidad puede superar 500% de daño base independientemente del tier
    cap_max = jugador.stats.get(habilidad["stat_req"], 10) * 5
    return min(dano, cap_max)
