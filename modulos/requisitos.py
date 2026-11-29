# Modulo: requisitos (Fragmento ampliado con Modo Observador)

import hashlib
import time
from modulos.config_segura import get_secret # Importamos tu sistema de secretos

class CoordinadorAgentes:
    def __init__(self):
        self.multiplicadores_mundo = {"drop_oro": 1.0, "dificultad_jefes": 1.0}
        self.log_transacciones = []
        # Obtenemos tu token secreto para el modo observador
        self.admin_token = get_secret("ADMIN_TOKEN", "TOKEN_POR_DEFECTO")

    def registrar_log_observador(self, mensaje: str, token_usuario: str):
        """
        Envía información solo si el token coincide. 
        Otros jugadores no verán esto porque su token será distinto o nulo.
        """
        if token_usuario == self.admin_token:
            print(f"[OBSERVADOR-ADMIN] {time.ctime()}: {mensaje}")
        # El resto de jugadores no reciben esta salida.

    def validar_transaccion(self, jugador_id, item_id, accion, token_usuario=None):
        sello = hashlib.sha256(f"{jugador_id}{item_id}{time.time()}".encode()).hexdigest()
        self.log_transacciones.append({"sello": sello, "jugador": jugador_id, "item": item_id})
        
        if len([t for t in self.log_transacciones if t["item"] == item_id]) > 1:
            self.registrar_log_observador(f"ALERTA DUP: {jugador_id} intentó clonar {item_id}", token_usuario)
            return False
        
        self.registrar_log_observador(f"Transacción OK: {jugador_id} -> {item_id}", token_usuario)
        return True

# ... [El resto de la lógica de Balanceo y Legado se mantiene] ...
