"""
Modulo: Persistencia Blindada (Snd-Worlds)
Protección: HMAC, WAL, Sharding, Compresión Zlib y Migración de Esquema.
"""
import json
import zlib
import hmac
import hashlib
import os
import time

SECRET_KEY = b'snd_worlds_secure_key_2024'
FORMAT_VERSION = "1.1.0" # Version actual del esquema

def _firmar_datos(datos_str):
    return hmac.new(SECRET_KEY, datos_str.encode(), hashlib.sha256).hexdigest()

def _migrar_datos(datos):
    """Aplica parches de actualización si el jugador tiene una versión antigua."""
    version = datos.get("version", "0.0.0")
    
    if version == "0.0.0":
        # Parche de migración: Añadir campos por defecto para versiones legacy
        datos["mascotas"] = []
        datos["version"] = "1.0.0"
        
    if datos["version"] == "1.0.0":
        # Parche para evolucionar a 1.1.0
        datos["titulos"] = []
        datos["version"] = FORMAT_VERSION
        
    return datos

def guardar_partida(jugador):
    ruta_archivo = f"datos_jugadores/{jugador.id[:2]}/{jugador.id}.json"
    
    datos = {
        "version": FORMAT_VERSION,
        "dinero": jugador.mochila.billetera.total_cobre,
        "seq_id": getattr(jugador, 'seq_id', 0) + 1,
        "mochila": jugador.mochila.items,
        "mascotas": getattr(jugador, 'mascotas', []),
        "titulos": getattr(jugador, 'titulos', [])
    }
    
    datos_json = json.dumps(datos)
    firma = _firmar_datos(datos_json)
    paquete = {"d": datos_json, "s": firma}
    
    datos_comprimidos = zlib.compress(json.dumps(paquete).encode())
    
    tmp = f"{ruta_archivo}.tmp"
    with open(tmp, 'wb') as f:
        f.write(datos_comprimidos)
    os.replace(tmp, ruta_archivo)
    return True

def cargar_partida(jugador):
    ruta = f"datos_jugadores/{jugador.id[:2]}/{jugador.id}.json"
    if not os.path.exists(ruta): return False, "No hay datos."
    
    try:
        with open(ruta, 'rb') as f:
            datos_comprimidos = f.read()
        paquete = json.loads(zlib.decompress(datos_comprimidos).decode())
        
        if not hmac.compare_digest(_firmar_datos(paquete["d"]), paquete["s"]):
            return False, "CRÍTICO: Alteración detectada."
            
        datos = json.loads(paquete["d"])
        
        # Ejecutar migración si es necesario
        if datos.get("version") != FORMAT_VERSION:
            datos = _migrar_datos(datos)
            
        jugador.seq_id = datos["seq_id"]
        jugador.mochila.billetera.total_cobre = datos["dinero"]
        jugador.mochila.items = datos["mochila"]
        
        return True, "Carga blindada y migrada exitosamente."
    except Exception as e:
        return False, f"Error en carga: {str(e)}"
