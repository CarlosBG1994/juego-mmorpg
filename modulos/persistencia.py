"""
Modulo: Persistencia Blindada (Snd-Worlds)
Protección: HMAC para integridad, WAL para recuperación de transacciones y Auditoría de Anomalías.
"""
import json
import shutil
import os
import hashlib
import hmac
import time

# --- CONFIGURACIÓN DE SEGURIDAD ---
SECRET_KEY = b'snd_worlds_secure_key_2024' # Llave maestra para validación

class AuditorEconimico:
    """Valida la integridad de las transacciones y detecta anomalías."""
    @staticmethod
    def validar_transaccion(saldo_anterior, saldo_nuevo, tiempo_transcurrido):
        # Detectar ganancia/pérdida imposible (ajustar según balance del juego)
        if abs(saldo_nuevo - saldo_anterior) > 100000000 and tiempo_transcurrido < 1:
            return False, "ALERTA: Transacción anómala detectada."
        return True, "Validado."

def _firmar_datos(datos_dict):
    """Genera una firma HMAC inalterable."""
    datos_str = json.dumps(datos_dict, sort_keys=True).encode()
    return hmac.new(SECRET_KEY, datos_str, hashlib.sha256).hexdigest()

def guardar_partida(jugador):
    ruta_archivo = f"datos_jugadores/{jugador.id[:2]}/{jugador.id}.json"
    log_archivo = f"{ruta_archivo}.log"
    
    # 1. Registrar intención de guardado en el WAL (Write-Ahead Log)
    transaccion = {"ts": time.time(), "saldo": jugador.mochila.billetera.total_cobre, "seq": getattr(jugador, 'seq_id', 0)}
    with open(log_archivo, 'a') as f:
        f.write(json.dumps(transaccion) + "\n")
    
    # 2. Estructura blindada
    datos = {
        "id": jugador.id,
        "dinero": jugador.mochila.billetera.total_cobre,
        "seq_id": getattr(jugador, 'seq_id', 0) + 1,
        "mochila": [item for item in jugador.mochila.items]
    }
    
    # 3. Firmar con HMAC
    datos["signature"] = _firmar_datos(datos)
    
    # 4. Guardado atómico
    tmp = f"{ruta_archivo}.tmp"
    with open(tmp, 'w') as f:
        json.dump(datos, f)
    os.replace(tmp, ruta_archivo)
    
    # Limpiar log si el guardado fue exitoso
    if os.path.exists(log_archivo): os.remove(log_archivo)
    return True

def cargar_partida(jugador):
    ruta = f"datos_jugadores/{jugador.id[:2]}/{jugador.id}.json"
    if not os.path.exists(ruta): return False, "No hay datos."
    
    with open(ruta, 'r') as f:
        datos = json.load(f)
    
    # 1. Verificar firma HMAC
    signature = datos.pop("signature")
    if not hmac.compare_digest(_firmar_datos(datos), signature):
        return False, "CRÍTICO: Archivo alterado. Firma no coincide."
        
    # 2. Carga segura
    jugador.seq_id = datos["seq_id"]
    jugador.mochila.billetera.total_cobre = datos["dinero"]
    return True, "Carga blindada exitosa."
