"""
Modulo: Monturas de Snd-Worlds
Gestiona el transporte, establos, subastas, eventos climáticos y economía.
"""

from modulos.economia_y_comercio import VALOR_COBRE

# --- ECONOMÍA DE MOBILIARIO Y TIENDA ---
def comprar_mobiliario(jugador, nombre_mueble: str, establo: object):
    """
    Compra mobiliario usando la billetera del jugador.
    Valida si el mueble es neutral o específico de la raza del jugador.
    """
    mueble = MOBILIARIO_RACIAL.get(nombre_mueble)
    if not mueble:
        return False, "Objeto no encontrado."
    
    # Restricción racial
    if "Racial" in nombre_mueble and establo.raza != nombre_mueble.split("_")[0]:
        return False, "No puedes instalar mobiliario de otra raza."

    if jugador.mochila.billetera.retirar_cobre(mueble["precio"], "Compra mobiliario"):
        establo.instalar_mueble(nombre_mueble)
        return True, "Mobiliario instalado en el establo."
    return False, "Fondos insuficientes."

# --- EVENTOS DE CLIMA DINÁMICO ---
EVENTOS_CLIMA = {
    "Tormenta de Arena": {
        "efecto": "Duplica fatiga por movimiento",
        "zonas": ["Reino Hombre Bestia", "Zonas Neutrales"],
        "resistencia": "Monturas de tipo 'Bestia'"
    },
    "Ventisca Eterna": {
        "efecto": "Reduce velocidad en un 50%",
        "zonas": ["Reino Enano"],
        "resistencia": "Monturas 'Rúnicas' o 'Enanas'"
    },
    "Aurora Mística": {
        "efecto": "Aumenta velocidad un 20% en monturas de alta rareza",
        "zonas": ["Reino Elfo"],
        "resistencia": "Monturas 'Leyenda' y 'Mítica'"
    },
    "Lluvia de Llama Dorada": {
        "efecto": "Restaura 5% de fatiga por minuto",
        "zonas": ["Reino Humano"],
        "resistencia": "Todas las monturas"
    }
}

def aplicar_evento_clima(montura, zona: str):
    """
    Ajusta el comportamiento de la montura según el clima de la zona.
    Llamado por el motor del juego.
    """
    evento = EVENTOS_CLIMA.get(zona)
    if not evento: return None
    
    # Lógica simplificada de interacción
    if "Lluvia de Llama Dorada" in zona:
        montura.fatiga = max(0, montura.fatiga - 5)
    return evento
