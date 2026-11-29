"""
Modulo: Razas y Clases de Snd-Worlds
Contrato de Interoperabilidad: Este módulo actúa como el Registro Maestro.
"""

# --- CONTRATO DE DATOS (Protocolo de Comunicación) ---
# Todos los agentes deben referenciar estos ID maestros para evitar solapamientos.
MAESTRO_IDENTIFICADORES = {
    "RAZAS": ["HUMANO", "ELFO", "ENANO", "HOMBRE_BESTIA", "DRACONICA"],
    "ARMADURAS": ["TELA", "CUERO", "MALLA", "PLACAS"],
    "ESTADOS_SEGURIDAD": {"OK": 200, "ALERTA": 403, "ERROR": 500}
}

def exportar_metadatos_maestros() -> dict:
    """
    Función que los otros agentes deben llamar al iniciar.
    Provee una 'llave' universal para que no haya errores de sintaxis.
    """
    return {
        "versión": "1.0.0",
        "ids_validos": MAESTRO_IDENTIFICADORES,
        "schema_restricciones": ARMADURAS_PERMITIDAS
    }

# --- PROTOCOLO DE CONCILIACIÓN ENTRE AGENTES ---
def recibir_sincronizacion(agente_emisor: str, datos_ajenos: dict):
    """
    Protocolo para recibir información de otros agentes (ej: Agente de Misiones 
    informando sobre una recompensa) y validar que no rompa mis reglas.
    """
    # Ejemplo: Si el Agente de Misiones intenta dar una Armadura, validamos aquí
    if "armadura_id" in datos_ajenos:
        if not validar_uso_equipo_blindado(datos_ajenos["clase"], datos_ajenos["armadura_id"]):
            return {"status": 403, "mensaje": f"Conflicto detectado con el Agente {agente_emisor}"}
    return {"status": 200, "mensaje": "Datos conciliados sin solapamientos"}

# ... [Mantenemos las funciones previas de cálculo, blindaje y validación] ...
