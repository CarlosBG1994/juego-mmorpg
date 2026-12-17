# --- ADICIÓN FINAL: BLINDAJE DE IDENTIDAD BIOLÓGICA ---

class ValidadorRacial:
    RESTRICCIONES = {
        "Elfo": {"PROHIBIDO": ["Clérigo"]},
        "Enano": {"PERMITIDO": ["Guerrero Pesado", "Defensor Rúnico", "Campeón Rúnico", "Púgil", "Ballestero", "Asesino", "Mago de Batalla", "Invocador", "Clérigo"]}
    }

    @staticmethod
    def validar(raza, clase):
        reglas = ValidadorRacial.RESTRICCIONES.get(raza, {})
        if clase in reglas.get("PROHIBIDO", []):
            return False
        return True

# En la clase Jugador del Integrador:
def cambiar_clase(self, nueva_clase):
    if ValidadorRacial.validar(self.raza, nueva_clase):
        self.clase = nueva_clase
        return True
    return False, "Regla de Raza violada: Esta clase no está disponible para tu raza."
