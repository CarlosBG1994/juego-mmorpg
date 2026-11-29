"""
Modulo: Economia y Comercio de Snd-Worlds
Reglas:
- Búsquedas: Los jugadores pueden publicar anuncios de compra.
- LUK (Suerte): Afecta la probabilidad de obtener mejores tiers en el loot.
"""

import time
import random

VALOR_COBRE = {"cobre": 1, "plata": 100, "oro": 10_000, "diamante": 1_000_000, "platino": 100_000_000}
VALOR_MINIMO_POR_TIER = {"VI": 100, "V": 500, "IV": 2_000, "III": 10_000, "II": 100_000, "I": 1_000_000}

class Billetera:
    def __init__(self, cobre: int = 0):
        self.total_cobre = cobre
        self.logs = []

    def depositar(self, cobre: int, razon: str = "General"):
        self.total_cobre += cobre
        self.logs.append({"ts": time.time(), "cambio": +cobre, "razon": razon})

    def retirar_cobre(self, total: int, razon: str = "General") -> bool:
        if self.total_cobre >= total:
            self.total_cobre -= total
            self.logs.append({"ts": time.time(), "cambio": -total, "razon": razon})
            return True
        return False

# --- NUEVA FUNCIÓN: Lógica de Loot basada en Suerte ---
def calcular_drop_suerte(jugador_stats: dict) -> str:
    """Calcula el tier del objeto según la suerte (LUK)."""
    luk = jugador_stats.get("LUK", 10)
    roll = random.randint(1, 100) + (luk // 2)
    
    if roll > 95: return "I"     # Mítica
    if roll > 80: return "II"    # Leyenda
    if roll > 60: return "III"   # Ultra Raro
    if roll > 40: return "IV"    # Raro
    return "VI"                  # Común

class SistemaComercio:
    subastas_activas = []
    busquedas_activas = [] # Sistema de Wanted Ads
    almacen_escrow = {}
    items_en_subasta = set()

    @classmethod
    def publicar_busqueda(cls, jugador: object, item_nombre: str, precio_ofrecido: int):
        # El dinero se retira inmediatamente para garantizar la compra
        if jugador.mochila.billetera.retirar_cobre(precio_ofrecido, f"Reserva búsqueda: {item_nombre}"):
            cls.busquedas_activas.append({
                "comprador": jugador.nombre,
                "item_nombre": item_nombre,
                "precio": precio_ofrecido
            })
            return True, "Anuncio publicado. Fondos reservados."
        return False, "Fondos insuficientes para reservar el objeto."

    @classmethod
    def cumplir_busqueda(cls, vendedor: object, indice_busqueda: int, item: dict):
        anuncio = cls.busquedas_activas.pop(indice_busqueda)
        precio = anuncio["precio"]
        # Pago directo al vendedor
        vendedor.mochila.billetera.depositar(precio, f"Venta directa: {anuncio['item_nombre']}")
        return True, "Venta completada por anuncio de búsqueda."

# ... (El resto de la lógica de Subasta, Escrow y Mochila permanece intacta)
