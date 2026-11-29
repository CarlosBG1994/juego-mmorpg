"""
Modulo: World Sync
Responsabilidad: Gestión de carga, sincronización y estructura de Snapshot optimizada.
Mejora: Definición de 'data' para sincronización visual de misiones en grupo.
"""

# ... (GestorZonas y SincronizadorGrupo permanecen iguales) ...

class MotorStreamingMundo:
    snapshots = {} 

    @classmethod
    def crear_snapshot(cls, id_entidad, pos_x, pos_y, estado_datos):
        """
        Estructura de 'estado_datos' para asegurar cooperación en grupo:
        - hp_pct: Vital para sanadores.
        - anim: ID de acción actual para fluidez visual.
        - dir: Dirección hacia donde mira el personaje.
        - g_id: ID de grupo para resaltar aliados en el minimapa.
        - t_id: Objetivo actual (target) para coordinar ataques.
        """
        return {
            "ts": time.time(),
            "pos": (pos_x, pos_y),
            "data": {
                "hp_pct": estado_datos.get("hp_pct", 100),
                "anim": estado_datos.get("anim", 0),
                "dir": estado_datos.get("dir", 0),
                "g_id": estado_datos.get("g_id", None),
                "t_id": estado_datos.get("t_id", None)
            }
        }

    # ... (procesar_snapshot e interpolar_posicion permanecen iguales) ...
