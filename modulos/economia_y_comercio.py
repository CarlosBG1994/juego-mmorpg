"""
Modulo: Economia, Comercio y Gremios de Snd-Worlds
- Comercio: Subastas, Búsquedas, Escrow, Inflación y Banco.
- Gremios: Talleres de Reforja/Desmantelamiento, Reputación de Comerciante.
- Logística: Sistema de Caravanas inter-reinos con riesgo PvP.
"""

import time
import random

# --- ESTRUCTURAS BASE ---
VALOR_COBRE = {"cobre": 1, "plata": 100, "oro": 10_000, "diamante": 1_000_000, "platino": 100_000_000}

class SistemaGremioComercial:
    """
    Gestiona los puntos físicos (Gremios) donde se realizan talleres 
    y se organizan caravanas.
    """
    reputacion_jugadores = {} # {jugador_id: puntos}
    caravanas_activas = []

    @classmethod
    def desmantelar_objeto(cls, jugador: object, item_id: str):
        """Taller: Convierte un objeto en materiales base, recuperando 20% del valor."""
        item = jugador.mochila.eliminar_item(item_id)
        if item:
            reembolso = item.get("valor_base", 100) // 5
            jugador.mochila.billetera.depositar(reembolso, "Desmantelamiento en Gremio")
            cls._aumentar_reputacion(jugador.id, 5)
            return True, f"Objeto desmantelado. Has recibido {reembolso} cobre."
        return False, "Objeto no encontrado."

    @classmethod
    def iniciar_caravana(cls, jugador: object, ruta: str, valor_carga: int):
        """Envío inter-reinos: Riesgo de pérdida a cambio de evitar impuestos regionales."""
        if jugador.mochila.billetera.retirar_cobre(1000, "Tasa de caravana"):
            # Probabilidad de éxito basada en AGI (Agilidad)
            exito = random.random() > 0.3
            if exito:
                jugador.mochila.billetera.depositar(valor_carga * 1.5, "Venta en caravana exitosa")
                return True, "Caravana llegó con éxito a destino."
            else:
                return False, "¡Caravana atacada! Has perdido la carga."
        return False, "Fondos insuficientes para la caravana."

    @classmethod
    def _aumentar_reputacion(cls, jugador_id: str, puntos: int):
        cls.reputacion_jugadores[jugador_id] = cls.reputacion_jugadores.get(jugador_id, 0) + puntos

class TallerReforja:
    """Permite mejorar estadísticas de objetos a cambio de altas sumas de oro."""
    @classmethod
    def reforzar(cls, jugador: object, item: dict, nivel: int):
        coste = nivel * 50_000 # 50k cobre por nivel
        if jugador.mochila.billetera.retirar_cobre(coste, "Reforja de objeto"):
            item["stat_bonus"] = item.get("stat_bonus", 0) + nivel
            return True, "Objeto reforzado con éxito."
        return False, "Fondos insuficientes para la reforja."

# --- (Mantengo intactas las clases Billetera, Mochila, SistemaEconomicoGlobal y SistemaComercio previas) ---
