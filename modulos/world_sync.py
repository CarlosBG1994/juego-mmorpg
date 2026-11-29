"""
Modulo: World Sync
Responsabilidad: Gestión de carga masiva, particionamiento y sincronización total.
Mejora: Estructura de Snapshot para interpolación fluida y validación de estado.
"""

import math
import time

class GestorZonas:
    def __init__(self):
        self.particiones_activas = {}
        self.instancias_mazmorras = {} 

    def registrar_jugador_en_zona(self, id_jugador: str, zona: str):
        if zona not in self.particiones_activas:
            self.particiones_activas[zona] = []
        self.particiones_activas[zona].append(id_jugador)
        return f"Jugador {id_jugador} asignado a la partición {zona}."

class SincronizadorGrupo:
    def __init__(self):
        self.grupos_activos = {} 
        self.listas_amigos = {}  

    def puede_ver_en_mapa(self, observador_id: str, objetivo_id: str, id_grupo: str):
        if observador_id == objetivo_id: return True
        if id_grupo in self.grupos_activos and objetivo_id in self.grupos_activos[id_grupo]["miembros"]:
            return True
        return objetivo_id in self.listas_amigos.get(observador_id, [])

class MotorStreamingMundo:
    # Buffer de snapshots para interpolación: {id_entidad: [prev_snapshot, actual_snapshot]}
    snapshots = {} 

    @classmethod
    def crear_snapshot(cls, id_entidad, pos_x, pos_y, estado_datos):
        """
        Estructura optimizada del Snapshot:
        - ts: Tiempo del servidor (crucial para interpolación).
        - pos: Coordenadas.
        - data: Estado mínimo (ej: HP, animación actual, dirección).
        """
        return {
            "ts": time.time(),
            "pos": (pos_x, pos_y),
            "data": estado_datos 
        }

    @classmethod
    def procesar_snapshot(cls, id_entidad, nuevo_snapshot):
        """
        Almacena el snapshot actual y mueve el anterior al buffer,
        permitiendo que el cliente interpole entre ambos.
        """
        if id_entidad not in cls.snapshots:
            cls.snapshots[id_entidad] = [nuevo_snapshot, nuevo_snapshot]
        else:
            # Mantenemos solo los dos últimos para calcular el vector de movimiento
            cls.snapshots[id_entidad] = [cls.snapshots[id_entidad][1], nuevo_snapshot]

    @classmethod
    def interpolar_posicion(cls, id_entidad, factor_tiempo):
        """
        Calcula la posición visual suavizada entre dos snapshots.
        factor_tiempo: valor entre 0 y 1 (proporción de tiempo transcurrido).
        """
        if id_entidad not in cls.snapshots: return None
        s1, s2 = cls.snapshots[id_entidad]
        
        # Interpolación lineal simple (LERP)
        x = s1["pos"][0] + (s2["pos"][0] - s1["pos"][0]) * factor_tiempo
        y = s1["pos"][1] + (s2["pos"][1] - s1["pos"][1]) * factor_tiempo
        return (x, y)

    @classmethod
    def validar_y_actualizar(cls, jugador, habilidad_id, objetivo, posicion_final):
        """
        Coordinación con otros agentes para validar el daño antes de crear el Snapshot.
        """
        # Aquí se integraría la validación contra 'modulos.habilidades' y 'modulos.progresion_y_stats'
        # El snapshot solo se crea si el servidor valida la acción.
        pass
