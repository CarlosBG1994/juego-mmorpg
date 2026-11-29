# --- INTEGRACIÓN COMPLETA: GESTIÓN DE SUBASTAS, RESTRICCIONES DE CLASE Y AUDITORÍA ---

import time

class AgenteHabilidades:
    @staticmethod
    def validar_restriccion_clase(clase_jugador, habilidad_id):
        """Valida que la clase pueda usar la habilidad (Regla 2 base)."""
        restricciones = {"Mago": ["Furia del Nexo"], "Caballero": ["Golpe Pesado"]}
        habilidad = "Furia del Nexo" 
        if clase_jugador in restricciones and habilidad in restricciones[clase_jugador]:
            return True
        return False

    @staticmethod
    def asignar_skill_jefe(jefe_nivel):
        tier = "VI" if jefe_nivel < 20 else "III"
        return {"id": "BOSS_SKILL_01", "nombre": "Furia del Nexo", "tier": tier}

class AuditoriaSubastas:
    """Sistema de log exclusivo para auditoría de transacciones en subastas."""
    registro_auditoria = []

    @classmethod
    def registrar_transaccion(cls, vendedor_id, comprador_id, item, precio):
        log = {
            "timestamp": time.time(),
            "vendedor": vendedor_id,
            "comprador": comprador_id,
            "item": item,
            "precio": precio
        }
        cls.registro_auditoria.append(log)
        EventBus.emit("AUDITORIA_SUBASTA", log)

    @classmethod
    def obtener_historial(cls, jugador_id):
        return [log for log in cls.registro_auditoria if log["vendedor"] == jugador_id or log["comprador"] == jugador_id]

class GestorFacciones:
    """Configura el prestigio y las facciones para los continentes ocultos (niveles 100 a 300)."""
    facciones_disponibles = {
        "Vientos": {"nombre": "Hermandad del Viento", "min_prestigio": 1000},
        "Abisal": {"nombre": "Legión de la Fractura", "min_prestigio": 2500},
        "Celestial": {"nombre": "Corte de los Serafines", "min_prestigio": 5000},
        "Nucleo": {"nombre": "Consejero del Nexo Global", "min_prestigio": 10000}
    }

    @staticmethod
    def verificar_acceso_continente(continente_id, prestigio_jugador):
        faccion = GestorFacciones.facciones_disponibles.get(continente_id)
        if not faccion:
            return True # Continente primordial sin restricciones
        
        if prestigio_jugador >= faccion["min_prestigio"]:
            return True, "Acceso concedido por prestigio de facción."
        return False, f"Requiere {faccion['min_prestigio']} de prestigio con {faccion['nombre']}."

class AgenteSubasta:
    subastas_activas = {} # {jugador_id: [lista_items]}

    @classmethod
    def gestionar_interfaz(cls, jugador_id, accion, item=None):
        if accion == "LISTAR":
            cls.subastas_activas.setdefault(jugador_id, []).append(item)
            return True, "Item listado en subasta."
        elif accion == "VER":
            return True, cls.subastas_activas.get(jugador_id, [])
        return False, "Acción no reconocida."

    @classmethod
    def comprar_item(cls, comprador_id, vendedor_id, item_index, precio):
        """Ejecuta la compra y dispara el log de auditoría."""
        if vendedor_id in cls.subastas_activas and len(cls.subastas_activas[vendedor_id]) > item_index:
            item = cls.subastas_activas[vendedor_id].pop(item_index)
            AuditoriaSubastas.registrar_transaccion(vendedor_id, comprador_id, item, precio)
            return True, f"Compra exitosa de {item}."
        return False, "Item no disponible."

class Jugador:
    def __init__(self, id_jugador, raza, clase):
        self.id = id_jugador
        self.raza = raza
        self.clase = clase
        self.prestigio = 0

    def equipar_habilidad(self, habilidad_id):
        if not AgenteHabilidades.validar_restriccion_clase(self.clase, habilidad_id):
            return False, "Clase incompatible con esta habilidad."
        return True, "Habilidad equipada."

    def abrir_panel_subastas(self):
        return AgenteSubasta.gestionar_interfaz(self.id, "VER")

    def vender_objeto(self, item, precio):
        return AgenteSubasta.gestionar_interfaz(self.id, "LISTAR", {"item": item, "precio": precio})

    def comprar_objeto_subasta(self, vendedor_id, index, precio):
        return AgenteSubasta.comprar_item(self.id, vendedor_id, index, precio)

    def ver_historial_auditoria(self):
        return AuditoriaSubastas.obtener_historial(self.id)

    def intentar_viajar_continente(self, continente_id):
        return GestorFacciones.verificar_acceso_continente(continente_id, self.prestigio)

# --- MANTENIMIENTO DEL EVENTBUS ---
class EventBus:
    @staticmethod
    def emit(evento, datos):
        print(f"[COORD] Evento '{evento}' difundido a todos los agentes.")
        return True
