"""
Modulo: Monturas de Snd-Worlds
Gestiona transporte, cría, establos, eventos, logros e interacciones de estado.
"""

# --- PASIVAS ÚNICAS POR MONTURA (No equipables, intrínsecas) ---
PASIVAS_MONTURAS = {
    "Explorador": "Revela cofres cercanos en el minimapa.",
    "Alforjas": "Reduce el peso de materiales en un 20%.",
    "Aguante": "Inmune a penalizaciones por clima.",
    "Etéreo": "Permite atravesar agua y terrenos difíciles."
}

class Montura:
    def __init__(self, id_montura, nombre, velocidad, bono_carga, precio, rareza, pasiva_unica, **kwargs):
        self.id = id_montura
        self.nombre = nombre
        self.velocidad = velocidad
        self.pasiva = pasiva_unica # Cada montura nace con una pasiva única
        # ... (resto de atributos previos: fatiga, aspecto, etc)

# --- INTERACCIÓN CON JUGADORES MONTADOS ---
def obtener_estado_interaccion(jugador, montura):
    """
    Define cómo interactúa el jugador montado con el entorno.
    """
    estado = {
        "es_visible": True,
        "puede_atacar": False, # Regla: Al estar montado no se puede usar combate directo
        "bono_interaccion": 0,
        "perfil_amenaza": 0.5 # Los montados son más visibles a los enemigos
    }
    
    # Interacción social: Los jugadores montados tienen un radio de chat más amplio
    if montura.rareza in ["Leyenda", "Mítica"]:
        estado["perfil_amenaza"] = 1.2 # Atraen más enemigos élite
        estado["bono_interaccion"] = 10 # Se les ve desde más lejos (estatus)
        
    return estado

def gestionar_desmontaje_forzado(jugador, montura, tipo_danho: str):
    """
    Si el jugador recibe daño mientras está montado, la montura se asusta.
    """
    if tipo_danho == "Directo":
        montura.fatiga = 100 # La montura se agota por el susto y se retira
        return True, "¡Has sido derribado! Tu montura ha huido a la seguridad del establo."
    return False, "Has resistido el golpe."
