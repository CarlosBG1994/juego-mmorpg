"""
Modulo: Misiones de Snd-Worlds
Gestiona la creación, seguimiento y finalización de misiones.
- Clasificación avanzada por categorías (Principal, Secundaria, Tutorial, Diaria, Cooperativa, Evento).
- Lógica unificada para todos los continentes y sistemas de reputación.
- Soporte para Escrow (Tablón de Gremio) y validación de Tiers de objetos (VI a IV).
"""

class Mision:
    def __init__(self, id_mision: str, titulo: str, descripcion: str, tipo: str, recompensa: dict, 
                 npc_emisor: str, historia: str, faccion: str = "Neutral", puntos_prestigio: int = 0, 
                 nivel_req: int = 1, es_repetible: bool = False, es_cooperativa: bool = False, 
                 requiere_clase: str = None, emisor_jugador: str = None):
        self.id = id_mision
        self.titulo = titulo
        self.descripcion = descripcion
        self.tipo = tipo  # "Principal", "Secundaria", "Tutorial", "Diaria", "Cooperativa", "Evento"
        self.recompensa = recompensa  # {"cobre": X, "exp": Y, "objeto": {"nombre": Z, "tier": T}}
        self.npc_emisor = npc_emisor
        self.historia = historia
        self.faccion = faccion
        self.puntos_prestigio = puntos_prestigio
        self.nivel_req = nivel_req
        self.es_repetible = es_repetible
        self.es_cooperativa = es_cooperativa
        self.requiere_clase = requiere_clase
        self.emisor_jugador = emisor_jugador
        self.estado = "Disponible"  # Disponible, Activa, Completada

    def aceptar_mision(self):
        self.estado = "Activa"

    def completar_mision(self):
        self.estado = "Completada"
        return self.recompensa


class GestorMisiones:
    def __init__(self):
        # Almacenes categorizados para acceso rápido
        self.misiones_disponibles = []
        self.misiones_activas = []
        self.misiones_historial = []
        
        # Sistemas auxiliares
        self.escrow_recompensas = {}
        self.prestigio_jugadores = {}  # Reputación persistente y unificada
        self.progresion_bloqueada = False

    def obtener_por_categoria(self, tipo_categoria: str):
        """Filtra y devuelve las misiones disponibles según su categoría."""
        return [m for m in self.misiones_disponibles if m.tipo == tipo_categoria]

    def agregar_mision(self, mision: Mision):
        """Añade una misión al sistema asegurando su categorización."""
        self.misiones_disponibles.append(mision)

    def activar_mision(self, id_mision: str, jugador_nivel: int = 1):
        """Activa una misión validando restricciones de nivel y progresión."""
        mision = next((m for m in self.misiones_disponibles if m.id == id_mision), None)
        if not mision:
            return False, "Misión no encontrada."
            
        if mision.tipo == "Principal" and self.progresion_bloqueada:
            return False, "La historia principal está en pausa. Busca el Nexo para continuar."
            
        if jugador_nivel < mision.nivel_req:
            return False, f"Nivel insuficiente. Requiere nivel {mision.nivel_req}."

        mision.aceptar_mision()
        self.misiones_activas.append(self.misiones_disponibles.pop(self.misiones_disponibles.index(mision)))
        return True, f"Misión '{mision.titulo}' aceptada con éxito."

    def entregar_mision(self, id_mision: str, jugador_id: str):
        """Lógica unificada para entrega de misiones, recompensas y reputación."""
        for activa in self.misiones_activas:
            if activa.id == id_mision:
                mision = activa
                
                # 1. Acumulación de prestigio para llaves de acceso a continentes ocultos
                self._actualizar_prestigio(jugador_id, mision.faccion, mision.puntos_prestigio)
                
                # 2. Liberar Escrow si es contrato de jugador
                if mision.emisor_jugador and mision.id in self.escrow_recompensas:
                    del self.escrow_recompensas[mision.id]

                recompensa = mision.completar_mision()
                
                # 3. Manejo de repetibles (Diarias / Infinitas)
                if mision.es_repetible:
                    mision.estado = "Disponible"
                    self.misiones_disponibles.append(mision)
                else:
                    self.misiones_historial.append(mision)
                    
                self.misiones_activas.remove(mision)
                return True, {"recompensa": recompensa, "prestigio_acumulado": mision.puntos_prestigio}
                
        return False, "Misión no encontrada en misiones activas."

    def _actualizar_prestigio(self, jugador_id, faccion, puntos):
        """Método unificado de reputación aplicable en todos los reinos y continentes."""
        if jugador_id not in self.prestigio_jugadores:
            self.prestigio_jugadores[jugador_id] = {}
        self.prestigio_jugadores[jugador_id][faccion] = self.prestigio_jugadores[jugador_id].get(faccion, 0) + puntos

    def publicar_mision_jugador(self, id_mision, titulo, recompensa, jugador_id, clase_req):
        """Publicación unificada en tablones con validación de Tiers VI a IV."""
        if "objeto" in recompensa and recompensa["objeto"].get("tier") not in ["VI", "V", "IV"]:
            return False, "Tier de objeto no válido para contrato público (Solo Tier VI a IV)."
        
        nueva = Mision(
            id_mision=id_mision,
            titulo=titulo,
            descripcion="Contrato privado de aventurero.",
            tipo="Secundaria",
            recompensa=recompensa,
            npc_emisor="Tablón del Gremio",
            historia="Petición firmada por un ciudadano del reino.",
            faccion="Neutral",
            puntos_prestigio=0,
            nivel_req=1,
            es_repetible=False,
            requiere_clase=clase_req,
            emisor_jugador=jugador_id
        )
        
        self.escrow_recompensas[id_mision] = recompensa
        self.misiones_disponibles.append(nueva)
        return True, "Misión publicada en el tablón y fondos retenidos en Escrow."

    def disparar_evento_frenesi(self, zona: str, nivel_ajustado: int):
        """Generación unificada de eventos de frenesí según el nivel del continente."""
        id_evento = f"EVT_{zona}_{nivel_ajustado}"
        evento = Mision(
            id_mision=id_evento,
            titulo="¡FRENESÍ EN LA ZONA!",
            descripcion="Los enemigos han enloquecido y duplican su fuerza.",
            tipo="Evento",
            recompensa={"cobre": nivel_ajustado * 200, "exp": nivel_ajustado * 300},
            npc_emisor="Sistema Global",
            historia="Anomalía temporal detectada en el sector.",
            faccion="Neutral",
            puntos_prestigio=50,
            nivel_req=nivel_ajustado,
            es_repetible=False,
            es_cooperativa=True
        )
        self.misiones_disponibles.append(evento)
        return True, f"Evento de frenesí lanzado en la zona {zona}."
