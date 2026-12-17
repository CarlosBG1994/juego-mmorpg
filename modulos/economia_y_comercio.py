"""
Modulo: Economia y Comercio de Snd-Worlds
Reglas:
- Monedas: 100 Cobre = 1 Plata | 100 Plata = 1 Oro | 100 Oro = 1 Diamante | 100 Diamante = 1 Platino.
- Mochila: capacidad base 20 espacios + bonificación por alforjas/montura.
- Subastas: Depósito de seguridad (Escrow), tasa de publicación (1%), comisión de venta (5%).
- Límite de tiempo: Estándar 1 hora (3600s). Tier I, II y III con aviso global y duración de 15 min (900s).
- Anti-sniping: Extensión de 2 minutos si hay puja en los últimos 5 minutos.
- Compra Inmediata (Buyout) y Pujas normales.
- Intercambio directo seguro entre dos jugadores con validación de espacio y rollback.
- Búsquedas de mercado (Wanted Ads) con reserva de fondos en Escrow.
- Impuestos dinámicos según el Reino (Humano, Elfo, Enano, Hombre Bestia).
- Banco Central con generación de intereses diarios.
- Contratos de Mercenarios con fondos retenidos hasta completar la misión.
- Suerte (LUK): Influye en el tier de botín obtenido.
- Gestor de Inflación: Quema del 2% en transacciones de alto valor (>= 1 Diamante).
"""

import time
import random

VALOR_COBRE = {
    "cobre": 1,
    "plata": 100,
    "oro": 10_000,
    "diamante": 1_000_000,
    "platino": 100_000_000
}

VALOR_MINIMO_POR_TIER = {
    "VI": 100,          # Común
    "V": 500,           # Poco común
    "IV": 2_000,        # Raro
    "III": 10_000,      # Ultra Raro
    "II": 100_000,      # Leyenda
    "I": 1_000_000      # Mítica
}


class Billetera:
    def __init__(self, cobre: int = 0):
        self.total_cobre = cobre
        self.logs = []

    def depositar(self, cobre: int = 0, plata: int = 0, oro: int = 0, diamante: int = 0, platino: int = 0, razon: str = "General"):
        suma = (
            cobre * VALOR_COBRE["cobre"]
            + plata * VALOR_COBRE["plata"]
            + oro * VALOR_COBRE["oro"]
            + diamante * VALOR_COBRE["diamante"]
            + platino * VALOR_COBRE["platino"]
        )
        self.total_cobre += suma
        self.logs.append({"ts": time.time(), "cambio": +suma, "razon": razon})

    def retirar_cobre(self, total: int, razon: str = "General") -> bool:
        if self.total_cobre >= total:
            self.total_cobre -= total
            self.logs.append({"ts": time.time(), "cambio": -total, "razon": razon})
            return True
        return False

    def desglose(self) -> dict:
        resto = self.total_cobre
        platino = resto // VALOR_COBRE["platino"]
        resto %= VALOR_COBRE["platino"]
        diamante = resto // VALOR_COBRE["diamante"]
        resto %= VALOR_COBRE["diamante"]
        oro = resto // VALOR_COBRE["oro"]
        resto %= VALOR_COBRE["oro"]
        plata = resto // VALOR_COBRE["plata"]
        resto %= VALOR_COBRE["plata"]
        return {
            "platino": platino,
            "diamante": diamante,
            "oro": oro,
            "plata": plata,
            "cobre": resto
        }


class Mochila:
    def __init__(self, capacidad_base: int = 20):
        self.items = []
        self.billetera = Billetera()
        self.capacidad_base = capacidad_base
        self.bono_carga_montura = 0

    @property
    def capacidad_total(self) -> int:
        return self.capacidad_base + self.bono_carga_montura

    def anadir_item(self, item: dict) -> bool:
        if len(self.items) < self.capacidad_total:
            self.items.append(item)
            return True
        return False

    def eliminar_item(self, item_id: str):
        for index, it in enumerate(self.items):
            if it.get("id") == item_id:
                return self.items.pop(index)
        return None

    def actualizar_bono_montura(self, bono: int):
        self.bono_carga_montura = bono


class GestorInflacion:
    """Controla la cantidad de moneda circulante quemando un % en transacciones de alto valor."""
    @staticmethod
    def aplicar_quema_moneda(cantidad: int) -> int:
        # A partir de 1 Diamante (1,000,000 cobre), se destruye el 2% para frenar la hiperinflación
        if cantidad >= VALOR_COBRE["diamante"]:
            return int(cantidad * 0.02)
        return 0


class SistemaEconomicoGlobal:
    banco_central = {} 
    impuestos_reino = {
        "Humano": 0.05,
        "Elfo": 0.04,
        "Enano": 0.02,
        "Hombre Bestia": 0.06
    }
    contratos_activos = {}

    @classmethod
    def aplicar_interes_bancario(cls, jugador_id: str):
        if jugador_id in cls.banco_central:
            cuenta = cls.banco_central[jugador_id]
            # 0.1% diario (cada 86,400 segundos)
            if time.time() - cuenta.get("ultimo_update", 0) > 86400:
                cuenta["saldo"] += int(cuenta["saldo"] * 0.001)
                cuenta["ultimo_update"] = time.time()

    @classmethod
    def depositar_banco(cls, jugador: object, cantidad_cobre: int) -> bool:
        if jugador.mochila.billetera.retirar_cobre(cantidad_cobre, "Depósito en Banco Central"):
            if jugador.id not in cls.banco_central:
                cls.banco_central[jugador.id] = {"saldo": 0, "ultimo_update": time.time()}
            cls.banco_central[jugador.id]["saldo"] += cantidad_cobre
            return True
        return False

    @classmethod
    def retirar_banco(cls, jugador: object, cantidad_cobre: int) -> bool:
        cuenta = cls.banco_central.get(jugador.id)
        if cuenta and cuenta["saldo"] >= cantidad_cobre:
            cuenta["saldo"] -= cantidad_cobre
            jugador.mochila.billetera.depositar(cobre=cantidad_cobre, razon="Retiro de Banco Central")
            return True
        return False

    @classmethod
    def crear_contrato_mercenario(cls, cliente: object, recompensa: int, tarea: str):
        if cliente.mochila.billetera.retirar_cobre(recompensa, f"Depósito contrato mercenario: {tarea}"):
            c_id = f"CT_{time.time()}_{random.randint(100, 999)}"
            cls.contratos_activos[c_id] = {
                "cliente": getattr(cliente, "nombre", "Cliente"),
                "pago": recompensa,
                "tarea": tarea,
                "activo": True
            }
            return True, c_id
        return False, "Fondos insuficientes para crear el contrato."

    @classmethod
    def completar_contrato(cls, contrato_id: str, mercenario: object):
        if contrato_id in cls.contratos_activos:
            contrato = cls.contratos_activos.pop(contrato_id)
            pago = contrato["pago"]
            mercenario.mochila.billetera.depositar(cobre=pago, razon=f"Recompensa contrato: {contrato['tarea']}")
            return True, f"Contrato '{contrato['tarea']}' liquidado con éxito ({pago} cobre recibido)."
        return False, "Contrato inexistente o ya finalizado."


def calcular_drop_suerte(jugador_stats: dict) -> str:
    """Calcula el Tier de botín en base al stat LUK (Suerte)."""
    luk = jugador_stats.get("LUK", 10)
    roll = random.randint(1, 100) + (luk // 2)
    if roll > 95:
        return "I"     # Mítica
    if roll > 80:
        return "II"    # Leyenda
    if roll > 60:
        return "III"   # Ultra Raro
    if roll > 40:
        return "IV"    # Raro
    if roll > 20:
        return "V"     # Poco Común
    return "VI"        # Común


class SistemaComercio:
    subastas_activas = []
    almacen_escrow = {}
    items_en_subasta = set()
    busquedas_activas = []
    historial_ventas = []
    
    TASA_PUBLICACION = 0.01  # 1% al publicar
    TASA_COMISION = 0.05     # 5% al vender

    @classmethod
    def publicar_en_subasta(cls, vendedor: object, item: dict, precio_inicio: int, precio_buyout: int = 0):
        item_id = item.get("id")
        if not item_id or item_id in cls.items_en_subasta:
            return False, "El objeto ya se encuentra en subasta o ID inválido."

        tier = item.get("tier", "VI")
        minimo = VALOR_MINIMO_POR_TIER.get(tier, 100)
        if precio_inicio < minimo:
            return False, f"Precio inferior al mínimo permitido por mercado ({minimo} cobre para Tier {tier})."

        if precio_buyout > 0 and precio_buyout < precio_inicio:
            return False, "El precio de compra inmediata (Buyout) no puede ser menor a la puja inicial."

        # Retiro atómico de mochila a Escrow
        item_data = vendedor.mochila.eliminar_item(item_id)
        if not item_data:
            return False, "El objeto no se encuentra en la mochila del vendedor."

        # Cobro de la tasa de publicación
        coste_publicacion = max(1, int(precio_inicio * cls.TASA_PUBLICACION))
        if not vendedor.mochila.billetera.retirar_cobre(coste_publicacion, f"Tasa publicación subasta: {item.get('nombre', item_id)}"):
            vendedor.mochila.anadir_item(item_data)
            return False, f"Fondos insuficientes para cubrir la tasa de publicación ({coste_publicacion} cobre)."

        cls.almacen_escrow[item_id] = item_data
        cls.items_en_subasta.add(item_id)

        # Duración: 15 min (900s) para alta gama Tier I-III con aviso global; 60 min (3600s) el resto
        es_alta_gama = tier in ["I", "II", "III"]
        duracion = 900 if es_alta_gama else 3600
        tiempo_fin = time.time() + duracion

        if es_alta_gama:
            print(f"📢 [AVISO GLOBAL] ¡Subasta extraordinaria de Tier {tier}! '{item.get('nombre', item_id)}' disponible durante 15 minutos.")

        subasta_id = f"SUB_{time.time()}_{item_id}"
        cls.subastas_activas.append({
            "subasta_id": subasta_id,
            "vendedor_id": getattr(vendedor, "id", "Anon"),
            "vendedor_nombre": getattr(vendedor, "nombre", "Aventurero"),
            "item_id": item_id,
            "item": item_data,
            "precio_actual": precio_inicio,
            "precio_buyout": precio_buyout,
            "mejor_pujador": None,
            "fin": tiempo_fin,
            "tier": tier
        })
        return True, f"Subasta registrada con éxito. Tasa abonada: {coste_publicacion} cobre."

    @classmethod
    def procesar_compra(cls, indice: int, comprador: object, tipo_compra: str = "normal", oferta_puja: int = 0):
        if indice < 0 or indice >= len(cls.subastas_activas):
            return False, "Índice de subasta inexistente."

        subasta = cls.subastas_activas[indice]
        ahora = time.time()

        if ahora > subasta["fin"]:
            return False, "La subasta ya ha finalizado."

        # Protección Anti-Sniping: Si quedan menos de 5 min (300s), se añaden 120 segundos
        if (subasta["fin"] - ahora) < 300:
            subasta["fin"] += 120

        item_id = subasta["item_id"]
        item_data = cls.almacen_escrow.get(item_id)

        # 1. Caso Compra Inmediata (Buyout)
        if tipo_compra == "buyout":
            if subasta["precio_buyout"] <= 0:
                return False, "Esta subasta no dispone de opción de compra inmediata."
            precio_pago = subasta["precio_buyout"]

            if not comprador.mochila.billetera.retirar_cobre(precio_pago, f"Compra Inmediata subasta: {item_id}"):
                return False, "Fondos insuficientes para compra inmediata."

            # Espacio en mochila del comprador
            if not comprador.mochila.anadir_item(item_data):
                comprador.mochila.billetera.depositar(cobre=precio_pago, razon="Reembolso: Mochila llena")
                return False, "Tu mochila está llena. No puedes recibir el objeto."

            # Liquidación económica
            comision = int(precio_pago * cls.TASA_COMISION)
            quema = GestorInflacion.aplicar_quema_moneda(precio_pago)
            pago_limpio = precio_pago - comision - quema

            cls.almacen_escrow.pop(item_id, None)
            cls.items_en_subasta.discard(item_id)
            cls.subastas_activas.pop(indice)

            cls.historial_ventas.append({
                "subasta_id": subasta["subasta_id"],
                "item_id": item_id,
                "vendedor": subasta["vendedor_nombre"],
                "comprador": getattr(comprador, "nombre", "Comprador"),
                "precio": precio_pago,
                "comision": comision,
                "quema_inflacion": quema,
                "ts": ahora
            })
            return True, f"¡Compra exitosa! Has obtenido '{item_data.get('nombre', item_id)}' por {precio_pago} cobre."

        # 2. Caso Puja Normal
        else:
            if oferta_puja <= subasta["precio_actual"]:
                return False, f"La puja debe superar el precio actual de {subasta['precio_actual']} cobre."

            if not comprador.mochila.billetera.retirar_cobre(oferta_puja, f"Puja en subasta: {item_id}"):
                return False, "Fondos insuficientes para formalizar la puja."

            # Reembolso al anterior pujador si existía
            if subasta["mejor_pujador"]:
                antiguo_pujador = subasta["mejor_pujador"]["objeto_jugador"]
                monto_antiguo = subasta["precio_actual"]
                antiguo_pujador.mochila.billetera.depositar(cobre=monto_antiguo, razon="Reembolso de puja superada")

            subasta["precio_actual"] = oferta_puja
            subasta["mejor_pujador"] = {
                "id": getattr(comprador, "id", "Pujador"),
                "nombre": getattr(comprador, "nombre", "Pujador"),
                "objeto_jugador": comprador
            }
            return True, f"Puja aceptada por {oferta_puja} cobre. Lideras la subasta."

    @classmethod
    def obtener_subastas_por_tier(cls, tier: str) -> list:
        return [s for s in cls.subastas_activas if s.get("tier") == tier]

    @classmethod
    def intercambio_directo(cls, jugador_a, jugador_b, item_id_a: str, item_id_b: str):
        """Intercambio seguro cara a cara entre dos aventureros."""
        item_a = jugador_a.mochila.eliminar_item(item_id_a)
        item_b = jugador_b.mochila.eliminar_item(item_id_b)

        if not item_a or not item_b:
            if item_a:
                jugador_a.mochila.anadir_item(item_a)
            if item_b:
                jugador_b.mochila.anadir_item(item_b)
            return False, "Uno de los objetos no fue hallado en el inventario."

        if (len(jugador_a.mochila.items) < jugador_a.mochila.capacidad_total and
                len(jugador_b.mochila.items) < jugador_b.mochila.capacidad_total):
            jugador_a.mochila.anadir_item(item_b)
            jugador_b.mochila.anadir_item(item_a)
            return True, "Intercambio completado satisfactoriamente."
        else:
            # Reversión de seguridad (Rollback)
            jugador_a.mochila.anadir_item(item_a)
            jugador_b.mochila.anadir_item(item_b)
            return False, "Espacio insuficiente en mochila de uno de los jugadores. Intercambio abortado."

    @classmethod
    def publicar_busqueda(cls, jugador: object, item_nombre: str, precio_ofrecido: int, reino: str):
        impuesto = SistemaEconomicoGlobal.impuestos_reino.get(reino, 0.05)
        quema = GestorInflacion.aplicar_quema_moneda(precio_ofrecido)
        coste_total = precio_ofrecido + int(precio_ofrecido * impuesto) + quema

        if jugador.mochila.billetera.retirar_cobre(coste_total, f"Publicar búsqueda de {item_nombre} en {reino}"):
            busqueda_id = f"BUSQ_{time.time()}_{random.randint(10, 99)}"
            cls.busquedas_activas.append({
                "id": busqueda_id,
                "comprador_id": getattr(jugador, "id", "Anon"),
                "comprador_nombre": getattr(jugador, "nombre", "Comprador"),
                "comprador_obj": jugador,
                "item_nombre": item_nombre,
                "precio_ofrecido": precio_ofrecido,
                "reino": reino
            })
            return True, f"Búsqueda registrada en el tablón de {reino}. Fondos retenidos en Escrow (Tasa quema: {quema} cobre)."
        return False, "Fondos insuficientes para publicar la búsqueda con sus impuestos asociados."

    @classmethod
    def cumplir_busqueda(cls, vendedor: object, indice_busqueda: int, item_id: str):
        if indice_busqueda < 0 or indice_busqueda >= len(cls.busquedas_activas):
            return False, "Anuncio de búsqueda inexistente."

        anuncio = cls.busquedas_activas[indice_busqueda]
        item_data = vendedor.mochila.eliminar_item(item_id)
        if not item_data:
            return False, "No posees el objeto requerido en tu mochila."

        comprador = anuncio["comprador_obj"]
        if not comprador.mochila.anadir_item(item_data):
            vendedor.mochila.anadir_item(item_data)
            return False, "El comprador tiene la mochila llena. No se pudo entregar el objeto."

        cls.busquedas_activas.pop(indice_busqueda)
        pago = anuncio["precio_ofrecido"]
        vendedor.mochila.billetera.depositar(cobre=pago, razon=f"Entrega por búsqueda de: {anuncio['item_nombre']}")
        return True, f"Entrega completada. Has recibido {pago} cobre del Escrow."

    @classmethod
    def obtener_notificaciones_mercado(cls, nombre_jugador: str) -> list:
        return [
            h for h in cls.historial_ventas 
            if h.get("vendedor") == nombre_jugador or h.get("comprador") == nombre_jugador
        ]
