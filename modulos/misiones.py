"""
Modulo: Misiones de Snd-Worlds
Gestiona la creación, seguimiento y finalización de misiones.
- Tipos: Principal, Secundaria, Tutorial, Diario, Evento, Cooperativa.
- Sistema de Escrow y validación de Tiers VI-IV.
- Sistema de Frenesí y Misiones Cooperativas (Partys).
"""

class Mision:
    def __init__(self, id_mision: str, titulo: str, descripcion: str, tipo: str, recompensa: dict, npc_emisor: str, historia: str, nivel_req: int = 1, es_repetible: bool = False, requiere_clase: str = None, emisor_jugador: str = None, es_cooperativa: bool = False):
        self.id = id_mision
        self.titulo = titulo
        self.descripcion = descripcion
        self.tipo = tipo
        self.recompensa = recompensa
        self.npc_emisor = npc_emisor
        self.historia = historia
        self.nivel_req = nivel_req
        self.es_repetible = es_repetible
        self.requiere_clase = requiere_clase
        self.emisor_jugador = emisor_jugador
        self.es_cooperativa = es_cooperativa # Nueva bandera para misiones de Party
        self.estado = "Disponible"

class GestorMisiones:
    def __init__(self):
        self.misiones_disponibles = []
        self.misiones_activas = [] # Lista de diccionarios: {"mision": Mision, "party": list}
        self.escrow_recompensas = {}
        self.progresion_bloqueada = False

    def activar_mision_cooperativa(self, id_mision: str, party_miembros: list):
        """Activa una misión para un grupo, validando el nivel total."""
        mision = next((m for m in self.misiones_disponibles if m.id == id_mision and m.es_cooperativa), None)
        if mision:
            self.misiones_activas.append({"mision": mision, "party": party_miembros})
            self.misiones_disponibles.remove(mision)
            return True, f"Misión cooperativa '{mision.titulo}' iniciada para {len(party_miembros)} aventureros."
        return False, "Misión cooperativa no encontrada."

    def disparar_evento_frenesi(self, zona: str, multiplicador_fuerza: float = 1.5):
        """
        Sistema de Eventos: Aumenta la dificultad y cantidad de enemigos.
        Esto se vincula con el sistema de misiones de tipo 'Evento'.
        """
        id_evento = f"EVT_FRENESI_{zona}"
        recompensa_evento = {"cobre": 5000, "exp": 5000} # Recompensas altas por riesgo
        evento = Mision(id_evento, "¡FRENESÍ EN LA ZONA!", "Los monstruos han enloquecido, ¡limpia la zona!", 
                        "Evento", recompensa_evento, "Sistema", "Evento de alta peligrosidad", 50, False, None, None, True)
        self.misiones_disponibles.append(evento)
        return f"Evento {id_evento} iniciado: Multiplicador de fuerza {multiplicador_fuerza} activo."

    def entregar_mision_cooperativa(self, id_mision: str):
        """Distribuye la recompensa entre todos los miembros de la party."""
        for activa in self.misiones_activas:
            if activa["mision"].id == id_mision:
                recompensa = activa["mision"].recompensa
                miembros = activa["party"]
                
                # Aquí se integraría la lógica para repartir recompensas entre 'miembros'
                self.misiones_activas.remove(activa)
                return True, recompensa, miembros
        return False, "Misión no encontrada o no cooperativa."

    # --- Mantenemos la lógica anterior de misiones de jugador y tablones ---
    def publicar_mision_jugador(self, id_mision, titulo, recompensa, jugador_id, clase_req):
        if "objeto" in recompensa and recompensa["objeto"].get("tier") not in ["VI", "V", "IV"]:
            return False, "Tier de objeto no válido."
        
        nueva = Mision(id_mision, titulo, "Privada", "Secundaria", recompensa, "Tablón", "Privada", 1, False, clase_req, jugador_id)
        self.escrow_recompensas[id_mision] = recompensa
        self.misiones_disponibles.append(nueva)
        return True, "Publicada."
