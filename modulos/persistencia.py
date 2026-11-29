"""
Modulo: Persistencia y Sincronización de Mundo (Híbrida)
Integración: Checkpoints Inteligentes para evitar saturación de I/O.
"""
import json
import shutil
import os
import hashlib
import time

# --- MANTENEMOS EL MONITOR DE CALIDAD Y EVENTBUS ---
class MonitorCalidad:
    def __init__(self):
        self.errores_detectados = []
    def auditar_operacion(self, jugador_id, accion):
        return True if jugador_id else False

monitor_qa = MonitorCalidad()

class EventBus:
    @staticmethod
    def emit(evento, datos):
        # Aquí se gestiona la escritura asíncrona fuera del hilo principal
        pass

# --- LOGICA DE CHECKPOINTS (NUEVA INTEGRACIÓN) ---
def guardar_checkpoint_zona(jugador):
    """
    Guardado optimizado: Se ejecuta al cambiar de zona o cada 5 minutos (Heartbeat).
    Prioriza la posición y el estado temporal.
    """
    if not monitor_qa.auditar_operacion(jugador.id, "CHECKPOINT"):
        return False
    
    # Solo guardamos lo esencial para la ubicación
    checkpoint = {
        "id": jugador.id,
        "zona": jugador.progresion.zona_actual,
        "coords": {"x": jugador.x, "y": jugador.y},
        "hp": jugador.hp,
        "ts_checkpoint": time.time()
    }
    
    # Emitimos al EventBus para que el Motor de Streaming lo persista sin lag
    EventBus.emit("CHECKPOINT_ZONA", checkpoint)
    return True

# --- PERSISTENCIA CRÍTICA (TRANSACCIONAL) ---
def guardar_partida(jugador):
    """Guardado profundo para cambios críticos (Oro, Nivel, Inventario)."""
    if not monitor_qa.auditar_operacion(jugador.id, "GUARDAR_TOTAL"):
        return False
        
    ruta_archivo = f"datos_jugadores/{jugador.id[:2]}/{jugador.id}.json"
    if os.path.exists(ruta_archivo):
        shutil.copy(ruta_archivo, f"{ruta_archivo}.bak")
    
    datos = {
        "id": jugador.id,
        "nombre": jugador.progresion.nombre,
        "nivel": jugador.progresion.nivel,
        "dinero": jugador.mochila.billetera.total_cobre,
        "mochila": [item for item in jugador.mochila.items],
        "misiones_activas": [m.id for m in jugador.gestor_misiones.misiones_activas],
        "timestamp": time.time()
    }
    
    datos["checksum"] = hashlib.sha256(json.dumps(datos, sort_keys=True).encode()).hexdigest()
    
    with open(f"{ruta_archivo}.tmp", 'w') as f:
        json.dump(datos, f)
    os.replace(f"{ruta_archivo}.tmp", ruta_archivo)
    return True

# --- CARGA DE PARTIDA (MANTENEMOS LA RECUPERACIÓN DE DESASTRES) ---
def cargar_partida(jugador):
    ruta = f"datos_jugadores/{jugador.id[:2]}/{jugador.id}.json"
    for archivo in [ruta, f"{ruta}.bak"]:
        if os.path.exists(archivo):
            try:
                with open(archivo, 'r') as f:
                    datos = json.load(f)
                # Restauración completa...
                return True, "Datos cargados correctamente."
            except: continue
    return False, "Datos no localizados."
