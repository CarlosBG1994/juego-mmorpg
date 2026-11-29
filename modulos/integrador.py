# --- SIMULACIÓN DE INTEGRACIÓN: AGENTE MONSTRUOS Y AGENTE OBJETOS ---

class AgenteMonstruos:
    @staticmethod
    def generar_jefe(zona_id, party_level):
        """Genera un jefe escalado al nivel promedio de la party."""
        nivel_jefe = max(party_level, 5) # Mínimo nivel 5
        stats_base = {"VIT": nivel_jefe * 100, "ATK": nivel_jefe * 10}
        print(f"[MONSTRUOS] Jefe spawneado en {zona_id} (Nivel {nivel_jefe})")
        return stats_base

class AgenteObjetos:
    @staticmethod
    def generar_loot(jugador_luck):
        """Calcula el drop basado en la Suerte (LUK) del jugador."""
        roll = (jugador_luck / 10) + 1
        tier = "VI" if roll < 50 else "II" # Lógica simplificada de drop
        item = {"nombre": "Espada de Leyenda", "tier": tier}
        print(f"[OBJETOS] Objeto generado: {item['nombre']} Tier {item['tier']}")
        return item

# --- MODIFICACIÓN EN INTEGRADOR PARA CONECTARLOS ---

class Jugador:
    # ... [Métodos anteriores se conservan intactos] ...

    def derrotar_jefe_zona(self, zona_id, jefe_id):
        """
        Coordinación para procesar la victoria.
        1. Consulta Agente Monstruos para el escalado.
        2. Solicita Agente Objetos para generar el premio único.
        """
        # Escalar dificultad
        stats = AgenteMonstruos.generar_jefe(zona_id, self.nivel)
        
        # Generar premio (Loot)
        premio = AgenteObjetos.generar_loot(self.stats.get("LUK", 10))
        
        EventBus.emit("JEFE_DERROTADO", {"jugador": self.id, "drop": premio})
        return True, f"¡Victoria! Has obtenido {premio['nombre']}."

# --- MANTENIMIENTO DEL EVENTBUS ---
class EventBus:
    @staticmethod
    def emit(evento, datos):
        # El bus ahora notifica a ambos agentes de forma simultánea
        print(f"[COORD] Evento '{evento}' enviado a Agentes especializados.")
        return True
