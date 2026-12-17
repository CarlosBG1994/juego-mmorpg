"""
Modulo: Mundo y PvE de Snd-Worlds
Gestiona los 4 reinos, arquitectura, bestiario avanzado y sistemas de combate dinámico.
"""

# --- [BESTIARIO DINÁMICO: HABILIDADES Y ESTADOS] ---
BESTIARIO_DETALLADO = {
    "Jefe_Bajo": {
        "nombre": "Lobo Alfa",
        "habilidades_activas": ["Zarpazo Rápido (Tier VI)", "Aullido de Terror (Tier V)"],
        "frenesi": {"hp_trigger": 0.20, "bonus": "Velocidad de ataque +50%, Daño +20%"},
        "estado_mundo_mod": {"Invasión": "Aullido Lúgubre (Debuff masivo)"}
    },
    "Jefe_Elite": {
        "nombre": "Comandante Abisal",
        "habilidades_activas": ["Carga Oscura (Tier IV)", "Sello de Vacío (Tier IV)", "Drenaje de Alma (Tier III)"],
        "frenesi": {"hp_trigger": 0.35, "bonus": "Escudo de Vacío (Inmune a CC), Daño reflejado 10%"},
        "estado_mundo_mod": {"Clima_Tormenta": "Convoca Rayos del Vacío (Daño AoE)"}
    },
    "Jefe_Nexo": {
        "nombre": "El Coloso del Nexo",
        "aspecto": "Constructo gigante de piedra rúnica.",
        "habilidades_activas": ["Láser del Nexo (Tier II)", "Onda Expansiva (Tier II)", "Invocar Fragmentos (Tier III)"],
        "frenesi": {"hp_trigger": 0.50, "bonus": "Invulnerabilidad parcial, Invoca 3 fragmentos cada 10s"},
        "estado_mundo_mod": {"Eclipse": "Láser del Nexo se vuelve continuo (Daño masivo)"}
    }
}

class Mazmorra:
    def __init__(self, nombre, zona, jefe):
        self.nombre = nombre
        self.zona = zona
        self.jefe = jefe
        self.respawn = 18 
    
    def obtener_estado_combate(self, hp_actual, hp_max, estado_mundo):
        """
        Calcula si el jefe activa Frenesí o modifica habilidades por el estado del mundo.
        """
        jefe_data = BESTIARIO_DETALLADO.get(self.jefe, {})
        hp_pct = hp_actual / hp_max
        
        acciones = []
        # Check Frenesí
        if hp_pct <= jefe_data["frenesi"]["hp_trigger"]:
            acciones.append(f"MODO FRENESÍ: {jefe_data['frenesi']['bonus']}")
            
        # Check Estado del Mundo
        if estado_mundo in jefe_data.get("estado_mundo_mod", {}):
            acciones.append(f"MODO MUNDO: {jefe_data['estado_mundo_mod'][estado_mundo]}")
            
        return acciones

    def derrotar_jefe(self):
        return f"¡{self.jefe} ha caído! Respawn en {self.respawn} min."

# --- [ARQUITECTURA Y ESTRUCTURA PREVIA SE MANTIENE] ---
ARQUITECTURA_REINOS = {
    "Reino Humano": {"estilo": "Medieval Imperial", "castillo": "Piedra blanca, 5 niveles"},
    "Reino Elfo": {"estilo": "Bio-Orgánico", "castillo": "Cristal flotante en árbol madre"},
    "Reino Enano": {"estilo": "Brutalismo Rúnico", "castillo": "Fortaleza inexpugnable de granito"},
    "Reino Hombre Bestia": {"estilo": "Tribal-Nómada", "castillo": "Fortaleza de piedra, huesos y cueros"}
}
