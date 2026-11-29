"""
Modulo: Economia y Comercio de Snd-Worlds
Reglas:
- Búsquedas, Impuestos Regionales, Banco, Contratos de Mercenarios.
- Sistema de Suerte (LUK) para Loot.
- Gestor de Inflación: Sistema de 'Quema' de moneda en transacciones de alto nivel.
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

class GestorInflacion:
    """Controla la cantidad de moneda circulante quemando un % en transacciones de alto valor."""
    @staticmethod
    def aplicar_quema_moneda(cantidad: int) -> int:
        # A partir de 1 Diamante, se quema un 2% adicional para controlar la inflación
        if cantidad >= VALOR_COBRE["diamante"]:
            quema = int(cantidad * 0.02)
            return quema
        return 0

class SistemaEconomicoGlobal:
    banco_central = {} 
    impuestos_reino = {"Humano": 0.05, "Elfo": 0.04, "Enano": 0.02, "Bestia": 0.06}
    contratos_activos = {}

    @classmethod
    def aplicar_interes_bancario(cls, jugador_id: str):
        if jugador_id in cls.banco_central:
            cuenta = cls.banco_central[jugador_id]
            if time.time() - cuenta["ultimo_update"] > 86400:
                cuenta["saldo"] += int(cuenta["saldo"] * 0.001)
                cuenta["ultimo_update"] = time.time()

    @classmethod
    def crear_contrato_mercenario(cls, cliente: object, recompensa: int, tarea: str):
        if cliente.mochila.billetera.retirar_cobre(recompensa, f"Depósito contrato: {tarea}"):
            c_id = f"CT_{time.time()}"
            cls.contratos_activos[c_id] = {"cliente": cliente.nombre, "pago": recompensa, "tarea": tarea}
            return True, c_id
        return False, "Fondos insuficientes."

def calcular_drop_suerte(jugador_stats: dict) -> str:
    roll = random.randint(1, 100) + (jugador_stats.get("LUK", 10) // 2)
    if roll > 95: return "I"
    if roll > 80: return "II"
    if roll > 60: return "III"
    if roll > 40: return "IV"
    return "VI"

class SistemaComercio:
    busquedas_activas = []
    
    @classmethod
    def publicar_busqueda(cls, jugador: object, item_nombre: str, precio_ofrecido: int, reino: str):
        impuesto = SistemaEconomicoGlobal.impuestos_reino.get(reino, 0.05)
        quema = GestorInflacion.aplicar_quema_moneda(precio_ofrecido)
        coste_total = precio_ofrecido + int(precio_ofrecido * impuesto) + quema
        
        if jugador.mochila.billetera.retirar_cobre(coste_total, f"Publicar búsqueda en {reino} (Incluye quema inflacionaria)"):
            cls.busquedas_activas.append({"jugador": jugador.nombre, "item": item_nombre, "precio": precio_ofrecido})
            return True, f"Búsqueda publicada. (Tasa de quema aplicada: {quema} cobre)."
        return False, "Fondos insuficientes."
