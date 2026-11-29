"""
Modulo: Mascotas de Snd-Worlds
Gestión avanzada: Lealtad, Evolución, Movimiento, Combate AoE, 
Sistema de Pasivas equipables y Sistema de Crianza (Fusión).
"""

class Mascota:
    def __init__(self, nombre: str, tipo: str, rareza: str, es_adquirible: bool = False, es_unica: bool = False):
        self.nombre = nombre
        self.tipo = tipo
        self.rareza = rareza
        self.nivel = 1
        self.lealtad = 50
        self.posicion = {"x": 0, "y": 0}
        self.rango_movimiento = 3
        self.stats_combate = {"ATK": 10, "DEF": 10, "VEL": 10}
        self.energia = 100
        self.puntos_entrenamiento = 0 
        
        self.habilidades_pasivas = {} 
        self.equipamiento = {"collar": None, "talisman": None} 
        self.habilidades_activas = [] 

    # --- NUEVO SISTEMA DE CRIANZA ---
    @staticmethod
    def criar(padre1, padre2, nombre_progenie: str):
        """Fusiona dos mascotas para crear una superior."""
        nueva_rareza = padre1.rareza # En un desarrollo futuro, aplicar lógica de probabilidad de salto de tier
        progenie = Mascota(nombre_progenie, padre1.tipo, nueva_rareza)
        
        # Heredar promedios de stats
        for stat in progenie.stats_combate:
            progenie.stats_combate[stat] = (padre1.stats_combate[stat] + padre2.stats_combate[stat]) // 2
        
        # Combinar pasivas
        progenie.habilidades_pasivas.update(padre1.habilidades_pasivas)
        progenie.habilidades_pasivas.update(padre2.habilidades_pasivas)
        
        return progenie

    # [Funciones previas de gestionar_pasiva, equipar, lealtad, moverse y usar_habilidad se conservan]
    def gestionar_pasiva(self, stat: str, valor: int):
        self.habilidades_pasivas[stat] = valor
        return f"La mascota ahora otorga {valor} de {stat}."

    def equipar_objeto(self, slot: str, nombre_objeto: str):
        if slot in self.equipamiento:
            self.equipamiento[slot] = nombre_objeto
            return True, f"Equipado {nombre_objeto} en {slot}."
        return False, "Slot no válido."

    def ajustar_lealtad(self, cambio: int):
        self.lealtad = max(0, min(100, self.lealtad + cambio))
        return f"Lealtad ajustada a {self.lealtad}."

    def obtener_bono_lealtad(self):
        return 0.8 + (self.lealtad / 250)

    def moverse(self, nueva_x: int, nueva_y: int):
        distancia = abs(nueva_x - self.posicion["x"]) + abs(nueva_y - self.posicion["y"])
        if distancia <= self.rango_movimiento:
            self.posicion["x"] = nueva_x
            self.posicion["y"] = nueva_y
            return True, f"{self.nombre} se desplazó a ({nueva_x}, {nueva_y})."
        return False, "Destino fuera de rango."

    def usar_habilidad(self, indice: int, objetivo_x: int, objetivo_y: int):
        if indice < len(self.habilidades_activas):
            hab = self.habilidades_activas[indice]
            distancia = abs(objetivo_x - self.posicion["x"]) + abs(objetivo_y - self.posicion["y"])
            if self.energia >= hab["coste"] and distancia <= hab["rango"]:
                self.energia -= hab["coste"]
                dano_final = hab["dano"] * self.obtener_bono_lealtad()
                return f"{self.nombre} usa {hab['nombre']} haciendo {dano_final:.1f} daño."
            return "Energía insuficiente o fuera de rango."
        return "Habilidad no encontrada."

# --- GESTOR DE REGISTRO Y CATÁLOGOS ---
# (Se conservan sin cambios)
class RegistroMascotas:
    catalogo_global = []

    @classmethod
    def anadir_mascota(cls, nombre, tipo, rareza, es_adquirible=False):
        nueva = {"nombre": nombre, "tipo": tipo, "rareza": rareza, "es_adquirible": es_adquirible}
        cls.catalogo_global.append(nueva)
        return f"Mascota '{nombre}' registrada exitosamente."

MASCOTAS_BASE = {"Humano": {"nombre": "Cachorro de Grifo", "pasiva": "STR"}, "Elfo": {"nombre": "Espíritu del Bosque", "pasiva": "INT"}, "Enano": {"nombre": "Gólem de Piedra", "pasiva": "VIT"}, "Hombre Bestia": {"nombre": "Cachorro de Lobo", "pasiva": "AGI"}}
CATALOGO_TIENDA_MASCOTAS = [{"nombre": "Gato Callejero", "precio": 500, "pasiva": "LUK"}, {"nombre": "Halcón Mensajero", "precio": 1200, "pasiva": "DES"}]
MASCOTAS_LEGENDARIAS = [{"nombre": "Pegaso", "mitologia": "Romana", "rareza": "Leyenda"}, {"nombre": "Qilin", "mitologia": "China", "rareza": "Leyenda"}]
MASCOTAS_MITICAS = [{"nombre": "Byakko", "elemento": "Metal", "rareza": "Mítica", "ataque": "Zarpazo del Tigre Blanco"}, {"nombre": "Suzaku", "elemento": "Fuego", "rareza": "Mítica", "ataque": "Llamarada Carmesí"}, {"nombre": "Genbu", "elemento": "Agua", "rareza": "Mítica", "ataque": "Escudo del Norte"}, {"nombre": "Seiryu", "elemento": "Wood", "rareza": "Mítica", "ataque": "Aliento del Dragón Azur"}, {"nombre": "Dragón del Nexo", "elemento": "Eter", "rareza": "Mítica", "ataque": "Pulso del Vacío"}]
