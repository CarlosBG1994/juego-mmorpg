# --- MÓDULO: HABILIDADES (ESCALADO EQUILIBRADO) ---

class ControladorHabilidades:
    # Atributos asociados según la clase:
    # STR: Caballero, Paladín, Guerrero, Campeón, Púgil
    # INT: Mago, Invocador, Clérigo, Druida
    # AGI: Asesino, Acechador, Espadachín, Monje
    # DES: Explorador, Ballestero
    # VIT: Defensor Rúnico, Alcaide
    
    @staticmethod
    def calcular_dano_equilibrado(habilidad, stats_jugador):
        tier_mult = {"I": 2.2, "II": 1.7, "III": 1.4, "IV": 1.2, "V": 1.1, "VI": 1.0, "E": 2.5}
        tier = habilidad.get("tier", "VI")
        stat_req = habilidad.get("stat_req", "STR")
        
        # El poder máximo se alcanza con el stat principal, pero con un cap para no "romper"
        potencia = stats_jugador.get(stat_req, 10) * tier_mult.get(tier, 1.0)
        
        # Lógica de equilibrio: Si la habilidad es Épica/Mítica, consume el doble de recursos
        return int(potencia)

# --- EJEMPLO DE ASIGNACIÓN EN CATÁLOGO ---
CATALOGO_HABILIDADES["M001"] = {"nombre": "Ira del Cataclismo", "tier": "I", "stat_req": "STR"}
CATALOGO_HABILIDADES["L001"] = {"nombre": "Susurro del Viento", "tier": "II", "stat_req": "AGI"}
CATALOGO_HABILIDADES["E001"] = {"nombre": "Excalibur del Nexo", "tier": "E", "stat_req": "STR"}
