"""
Modulo: Mascotas de Snd-Worlds
Gestión avanzada: Lealtad, Evolución, Movimiento, Combate AoE, 
Crianza, Sistema de Pasivas y Gestión de Fatiga para PvP.
"""

class Mascota:
    def __init__(self, nombre: str, tipo: str, rareza: str, es_adquirible: bool = False, es_unica: bool = False):
        self.nombre = nombre
        self.tipo = tipo
        self.rareza = rareza
        self.nivel = 1
        self.lealtad = 50
        
        # Posición y Movilidad
        self.posicion = {"x": 0, "y": 0}
        self.rango_movimiento = 3
        
        # Atributos de combate
        self.stats_combate = {"ATK": 10, "DEF": 10, "VEL": 10}
        self.energia = 100
        self.fatiga = 0 # Nueva variable: 0 a 100. Aumenta con acciones de combate.
        self.puntos_entrenamiento = 0 
        
        self.habilidades_pasivas = {} 
        self.equipamiento = {"collar": None, "talisman": None} 
        self.habilidades_activas = [] 

    # --- NUEVO: GESTIÓN DE FATIGA ---
    def aplicar_esfuerzo(self, costo: int):
        """Aumenta la fatiga tras acciones de combate."""
        self.fatiga = min(100, self.fatiga + costo)
        if self.fatiga > 80:
            return "Advertencia: Tu mascota está muy fatigada, su rendimiento bajará."
        return "Acción realizada."

    def descansar(self, unidades_tiempo: int):
        """Reduce la fatiga en establos o zonas de descanso."""
        self.fatiga = max(0, self.fatiga - (unidades_tiempo * 10))
        return f"{self.nombre} ha descansado. Fatiga actual: {self.fatiga}%"

    # --- CRIANZA (Se mantiene) ---
    @staticmethod
    def criar(padre1, padre2, nombre_progenie: str):
        nueva_rareza = padre1.rareza
        progenie = Mascota(nombre_progenie, padre1.tipo, nueva_rareza)
        for stat in progenie.stats_combate:
            progenie.stats_combate[stat] = (padre1.stats_combate[stat] + padre2.stats_combate[stat]) // 2
        progenie.habilidades_pasivas.update(padre1.habilidades_pasivas)
        progenie.habilidades_pasivas.update(padre2.habilidades_pasivas)
        return progenie

    # --- COMBATE Y MOVIMIENTO (Se mantienen) ---
    def moverse(self, nueva_x: int, nueva_y: int):
        if self.fatiga > 90: return False, "Demasiado fatigado para moverse."
        # ... (lógica de movimiento anterior)
        return True, f"{self.nombre} se desplazó."

    def usar_habilidad(self, indice: int, objetivo_x: int, objetivo_y: int):
        if self.fatiga > 70: return "Rendimiento reducido por fatiga."
        # ... (lógica de habilidad anterior)
        self.aplicar_esfuerzo(20)
        return f"{self.nombre} ejecutó habilidad."

    # [Resto de funciones (gestionar_pasiva, equipar_objeto, etc.) se conservan intactas]
    def gestionar_pasiva(self, stat: str, valor: int):
        self.habilidades_pasivas[stat] = valor
        return f"La mascota ahora otorga {valor} de {stat}."

    def equipar_objeto(self, slot: str, nombre_objeto: str):
        if slot in self.equipamiento:
            self.equipamiento[slot] = nombre_objeto
            return True, f"Equipado {nombre_objeto} en {slot}."
        return False, "Slot no válido."

# --- GESTOR Y CATÁLOGOS ---
# (Se conservan sin cambios)
class RegistroMascotas:
    catalogo_global = []
    @classmethod
    def anadir_mascota(cls, nombre, tipo, rareza, es_adquirible=False):
        nueva = {"nombre": nombre, "tipo": tipo, "rareza": rareza, "es_adquirible": es_adquirible}
        cls.catalogo_global.append(nueva)
        return f"Mascota '{nombre}' registrada exitosamente."

# [Catálogos MASCOTAS_BASE, TIENDA, LEGENDARIAS y MITICAS permanecen igual]
