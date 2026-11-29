# --- MÓDULO: HABILIDADES (CERRADO Y AUTOMATIZADO) ---

class GestorExpansiones:
    """Controla el desbloqueo automático de habilidades según el continente descubierto."""
    
    # Mapeo de niveles de continente para desbloqueo automático
    CAPAS_CONTINENTES = {
        "Primordial": 100,
        "Vientos": 150,
        "Abisal": 200,
        "Celestial": 250,
        "Nucleo": 300
    }

    @staticmethod
    def verificar_desbloqueo(jugador):
        """
        Ejecutado automáticamente por el servidor al cambiar de zona.
        Si el jugador llega a un nuevo continente, se activa el acceso a nuevos tiers.
        """
        nivel_actual = jugador.nivel
        for continente, limite in GestorExpansiones.CAPAS_CONTINENTES.items():
            if nivel_actual >= limite:
                # El sistema activa el pool de habilidades correspondiente
                return f"Continente {continente} activado. Nuevas habilidades legendarias disponibles."
        return None

# --- INTEGRACIÓN AUTOMÁTICA ---
# Al inicializar, el catálogo carga las habilidades base. 
# Al cambiar de continente, GestorExpansiones inyecta los nuevos sets proceduralmente.
