"""
Modulo: Misiones de Snd-Worlds
Gestiona la creación, seguimiento y finalización de misiones.
- Sistema de NPCs Especiales y Misiones Ocultas (Llaves de Continente).
"""

class Mision:
    def __init__(self, id_mision: str, titulo: str, descripcion: str, tipo: str, recompensa: dict, 
                 npc_emisor: str, historia: str, faccion: str = "Neutral", puntos_prestigio: int = 0, 
                 nivel_req: int = 1, es_oculta: bool = False, abre_continente: str = None):
        self.id = id_mision
        self.titulo = titulo
        self.descripcion = descripcion
        self.tipo = tipo # "Principal", "Secundaria", "Oculta"
        self.recompensa = recompensa
        self.npc_emisor = npc_emisor
        self.historia = historia
        self.faccion = faccion
        self.puntos_prestigio = puntos_prestigio
        self.nivel_req = nivel_req
        self.es_oculta = es_oculta             # Bandera para misiones secretas
        self.abre_continente = abre_continente # ID del continente que desbloquea
        self.estado = "Disponible"

class GestorMisiones:
    def __init__(self):
        self.misiones_disponibles = []
        self.misiones_activas = []
        self.progresion_bloqueada = True # Bloqueado por defecto hasta misión oculta
        self._inicializar_npcs_y_misiones_ocultas()

    def _inicializar_npcs_y_misiones_ocultas(self):
        """NPCs Especiales que actúan como llaves para los siguientes continentes."""
        npcs_especiales = [
            Mision("HID_01", "El Canto de las Islas", "Encuentra al anciano en la cueva de la costa.", "Oculta", 
                   {"exp": 5000}, "Anciano de los Vientos", "Un ermitaño que sabe cómo navegar las corrientes prohibidas.", 
                   "Neutral", 1000, 95, True, "Archipielago Vientos"),
            
            Mision("HID_02", "El Eco del Abismo", "Recupera la antorcha del caballero caído.", "Oculta", 
                   {"exp": 10000}, "Espíritu de Valerius", "Un espectro que patrulla las ruinas donde el mundo se partió.", 
                   "Neutral", 2000, 145, True, "Continente Abisal"),
            
            Mision("HID_03", "Juicio Celestial", "Demuestra tu valía ante el Serafín.", "Oculta", 
                   {"exp": 20000}, "Serafín Aethel", "Un ser de luz atrapado entre la tierra y los cielos.", 
                   "Neutral", 3000, 195, True, "Continente Celestial")
        ]
        self.misiones_disponibles.extend(npcs_especiales)

    def entregar_mision(self, id_mision: str, jugador_id: str):
        """Entrega misión, verifica si es oculta y desbloquea continente."""
        for activa in self.misiones_activas:
            mision = activa["mision"]
            if mision.id == id_mision:
                # Si la misión abre un continente, desbloqueamos la progresión
                if mision.abre_continente:
                    self.progresion_bloqueada = False
                    print(f"¡Continente {mision.abre_continente} DESBLOQUEADO!")
                
                self.misiones_activas.remove(activa)
                return True, "Misión completada con éxito."
        return False, "Misión no encontrada."

    def registrar_npc_mision(self, id_mision, npc_nombre, historia, titulo, tipo="Secundaria"):
        """NPCs normales que dan misiones de relleno y reputación."""
        nueva = Mision(id_mision, titulo, "Encargo de NPC", tipo, 
                       {"cobre": 100}, npc_nombre, historia, "Neutral", 10, 1, False)
        self.misiones_disponibles.append(nueva)
