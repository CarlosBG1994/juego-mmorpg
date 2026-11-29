"""
Modulo: Monturas de Snd-Worlds
Gestiona el transporte, establos, entrenamiento y economía de mantenimiento.
"""

# --- CATÁLOGO DE MEJORAS Y MUEBLES PARA ESTABLOS ---
TIENDAS_Y_MUEBLES = {
    "Comida": {
        "Pasto Común": {"coste": 100, "efecto": 20},
        "Manzana Dorada": {"coste": 1000, "efecto": 60},
        "Ambrosía": {"coste": 5000, "efecto": 100}
    },
    "Mobiliario": {
        "Pesebre de Madera": {"tier": 1, "precio": 1000, "bonus": 0.05},
        "Establo de Piedra": {"tier": 2, "precio": 5000, "bonus": 0.10},
        "Establo de Lujo Rúnico": {"tier": 3, "precio": 20000, "bonus": 0.25}
    }
}

class Establo:
    def __init__(self, propietario: str):
        self.propietario = propietario
        self.tier = 1  # Tiers 1 al 3
        self.muebles = []
        self.monturas_alojadas = []

    def mejorar_tier(self, precio: int):
        if self.tier < 3:
            self.tier += 1
            return True, f"Establo mejorado a Tier {self.tier}."
        return False, "Máximo nivel alcanzado."

    def obtener_bonus_recuperacion(self):
        # Bonus por tier y muebles
        bonus_muebles = sum([m.get("bonus", 0) for m in self.muebles])
        return (self.tier * 0.1) + bonus_muebles

class Montura:
    def __init__(self, id_montura: str, nombre: str, velocidad: float, bono_carga: int, 
                 precio: int, rareza: str = "Común", raza_req: str = None, aspecto: dict = None):
        self.id = id_montura
        self.nombre = nombre
        self.velocidad = velocidad
        self.bono_carga = bono_carga
        self.precio = precio
        self.rareza = rareza
        self.raza_req = raza_req
        self.aspecto = aspecto or {"modelo_3d": "default.fbx"}
        
        self.fatiga = 0
        self.nivel_maestria = 1
        
    def aplicar_reposo(self, bonus_establo: float):
        """Reduce fatiga basado en la calidad del establo."""
        reduccion = 30 + (30 * bonus_establo)
        self.fatiga = max(0, self.fatiga - int(reduccion))

    def alimentar(self, tipo_comida: str):
        efecto = TIENDAS_Y_MUEBLES["Comida"].get(tipo_comida, {}).get("efecto", 0)
        self.fatiga = max(0, self.fatiga - efecto)
        return f"Alimentado con {tipo_comida}. Fatiga actual: {self.fatiga}"

# --- GESTIÓN DE TIENDA ---
def comprar_montura(jugador, id_montura: str):
    montura = next((m for m in CATALOGO_MONTURAS if m.id == id_montura), None)
    if montura and jugador.mochila.billetera.retirar_cobre(montura.precio):
        return True, "Montura adquirida."
    return False, "Fondos insuficientes o montura no encontrada."
