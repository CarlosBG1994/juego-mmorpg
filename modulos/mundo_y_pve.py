"""
Modulo: Mundo y PvE de Snd-Worlds
Gestiona los 4 reinos, biomas, climas, oficios, jefes de zona, 
rutas fronterizas, drops y sinergia de fabricación.
"""

# --- [SISTEMA DE DROPS Y FABRICACIÓN] ---
TABLAS_DROP_JEFES = {
    "Jefe_Bajo": {"objetos": ["Piel de lobo", "Hierro base"], "prob_mitica": 0.01},
    "Jefe_Elite": {"objetos": ["Acero forjado", "Gema de poder", "Esencia de zona"], "prob_mitica": 0.05},
    "Jefe_Nexo": {"objetos": ["Fragmento del Nexo", "Arma legendaria"], "prob_mitica": 0.15}
}

RECETAS_SINTERGICAS = {
    "Arma_Legendaria": {"materiales": {"Fragmento del Nexo": 1, "Acero forjado": 5}, "nivel_min": 80},
    "Armadura_Elite": {"materiales": {"Esencia de zona": 3, "Piel de lobo": 10}, "nivel_min": 45},
    "Accesorio_Gema": {"materiales": {"Gema de poder": 2, "Hierro base": 5}, "nivel_min": 25}
}

# --- [ESTRUCTURA URBANA Y BIOMAS] ---
ESTRUCTURA_URBANA_REINOS = {
    "Reino Humano": {"entorno": "Planicies fértiles", "capital": "Fortaleza Solar", "castillo": "Castillo de Aurelius"},
    "Reino Elfo": {"entorno": "Bosques y praderas de éter", "capital": "Arbol Corazon de Sylva", "castillo": "Palacio de Cristal Élfico"},
    "Reino Enano": {"entorno": "Montañas escarpadas", "capital": "Forja Profunda de Kar-Drak", "castillo": "Ciudadela Forjaeterna"},
    "Reino Hombre Bestia": {"entorno": "Zonas áridas y oasis", "capital": "Bastion Primordial", "castillo": "Fortaleza de Kaelen"}
}

# --- [GESTIÓN DE JEFES Y MAZMORRAS] ---
GESTION_JEFES_ZONA = {
    "Zonas_1_15": {"jefes": ["Jefe Bandido", "Lobo Alfa"], "respawn": 15},
    "Zonas_46_60": {"jefes": ["Comandante Abisal", "Dragón Menor"], "respawn": 20},
    "Zonas_Neutrales": {"jefes": ["El Coloso del Nexo", "Avatar de Malakor'zeth"], "respawn": 20}
}

class GestorSinergiaArtesanal:
    @staticmethod
    def verificar_fabricacion(jugador, receta_id, inventario_materiales):
        receta = RECETAS_SINTERGICAS.get(receta_id)
        if not receta: return "Receta no encontrada."
        for mat, cant in receta["materiales"].items():
            if inventario_materiales.get(mat, 0) < cant:
                return f"Faltan materiales: {mat}."
        return "Materiales validados."

class Mazmorra:
    def __init__(self, nombre: str, nivel_recomendado: int, zona: str, jefe_final: str):
        self.nombre = nombre
        self.nivel_recomendado = nivel_recomendado
        self.zona = zona
        self.jefe_final = jefe_final
        self.respawn_jefe = 18 

    def derrotar_jefe(self):
        return f"¡{self.jefe_final} derrotado! Respawn en {self.respawn_jefe} min."

class GestorEventosMundo:
    @staticmethod
    def iniciar_evento_invasion(zona_origen, zona_destino):
        return f"¡ALERTA! Invasión desde {zona_origen} hacia {zona_destino}."

def obtener_escena_jugador(posicion_x, posicion_y):
    return {"entidades": "Renderizado 3D de alta definición", "clima": "Dinámico", "estado_jefes": "Activo"}
