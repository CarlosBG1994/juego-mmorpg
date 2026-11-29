"""
Modulo: Economia y Comercio de Snd-Worlds
Reglas:
- Búsquedas (Wanted Ads) con reserva de fondos.
- Suerte (LUK) calculada para loot.
- Impuestos regionales, Banco con intereses y Contratos de Mercenarios.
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

class SistemaEconomicoGlobal:
    banco_central = {} # {jugador_id: {"saldo": int, "ultimo_update": float}}
    impuestos_reino = {"Humano": 0.05, "Elfo": 0.04, "Enano": 0.02, "Bestia": 0.06}
    contratos_activos = {} # {id_contrato: {"cliente": str, "pago": int, "tarea": str}}

    @classmethod
    def aplicar_interes_bancario(cls, jugador_id: str):
        if jugador_id in cls.banco_central:
            cuenta = cls.banco_central[jugador_id]
            # 0.1% de interés si han pasado más de 24h (86400s)
            if time.time() - cuenta["ultimo_update"] > 86400:
                cuenta["saldo"] += int(cuenta["saldo"] * 0.001)
                cuenta["ultimo_update"] = time.time()

    @classmethod
    def crear_contrato_mercenario(cls, cliente: object, recompensa: int, tarea: str):
        # Escrow para servicios
        if cliente.mochila.billetera.retirar_cobre(recompensa, f"Depósito contrato: {tarea}"):
            c_id = f"CT_{time.time()}"
            cls.contratos_activos[c_id] = {"cliente": cliente.nombre, "pago": recompensa, "tarea": tarea}
            return True, c_id
        return False, "Fondos insuficientes."

    @classmethod
    def completar_contrato(cls, contrato_id: str, mercenario: object):
        if contrato_id in cls.contratos_activos:
            pago = cls.contratos_activos.pop(contrato_id)["pago"]
            mercenario.mochila.billetera.depositar(pago, "Pago por contrato completado")
            return True
        return False

# --- LÓGICA DE LOOT ---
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
        coste_total = precio_ofrecido + int(precio_ofrecido * impuesto)
        
        if jugador.mochila.billetera.retirar_cobre(coste_total, f"Publicar búsqueda en {reino}"):
            cls.busquedas_activas.append({"jugador": jugador.nombre, "item": item_nombre, "precio": precio_ofrecido})
            return True, f"Búsqueda publicada. Impuesto regional ({int(impuesto*100)}%) aplicado."
        return False, "Fondos insuficientes (impuesto incluido)."
