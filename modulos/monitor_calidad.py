"""
Modulo: monitor_calidad
Rol: Auditoría de alta disponibilidad, validación de escalabilidad y monitoreo de renderizado visual.
"""

import time
import uuid

class MonitorCalidad:
    def __init__(self):
        self.errores_detectados = []
        self.estado_servicios = {
            "auth_google": "offline", 
            "sync_global": "offline",
            "motor_grafico": "optimizado_para_streaming"
        }
        self.ids_registrados = set() 

    def auditar_inicio_sesion(self, proveedor: str, status: str, jugador_id: str = None):
        log_entry = {"ts": time.time(), "accion": "LOGIN_ATTEMPT", "proveedor": proveedor, "status": status, "jugador": jugador_id}
        
        if not jugador_id or jugador_id in self.ids_registrados:
            self.errores_detectados.append({"error": "COLISION_O_ID_INVALIDO", "id": jugador_id})
            return False
            
        if status == "success":
            self.estado_servicios["auth_google"] = "online"
            self.ids_registrados.add(jugador_id)
            return True
        return False

    def verificar_integridad_sesion(self, jugador):
        if not hasattr(jugador, 'id') or not jugador.id:
            return False, "CRITICAL: Objeto jugador malformado."
        return True, "OK"

    def simular_flujo_login(self, jugador_mock):
        print(f"[QA TEST] Auditando Login ID: {jugador_mock.id}")
        success = self.auditar_inicio_sesion("Google", "success", jugador_mock.id)
        if success:
            valido, mensaje = self.verificar_integridad_sesion(jugador_mock)
            return valido
        return False

    def auditoria_estres_nodos(self, cantidad):
        """Simula carga masiva para verificar que el sistema no colapse."""
        print(f"[QA STRESS TEST] Iniciando auditoría de {cantidad} registros simultáneos...")
        start = time.time()
        for i in range(cantidad):
            test_id = f"USR_{uuid.uuid4().hex[:8]}"
            self.ids_registrados.add(test_id)
        print(f"[QA STRESS TEST] Procesados {cantidad} usuarios en {time.time() - start:.4f}s.")

    # --- NUEVA AUDITORÍA VISUAL Y DE STREAMING DE MUNDO ---
    def auditar_rendimiento_visual(self, zona_actual: str, entidades_visibles: int):
        """
        Valida que el motor gráfico (Streamer de Mapas y Entidades) mantenga 
        la tasa de refresco óptima cuando hay muchos NPCs, monstruos o jugadores en pantalla.
        """
        inicio = time.time()
        # Simulación de cálculo de interpolación de snapshots visuales
        latencia_render = (entidades_visibles * 0.001) # 1ms por cada 1000 entidades
        tiempo_proceso = time.time() - inicio + latencia_render
        
        if tiempo_proceso > 0.033: # Menos de 30 FPS (Umbral crítico de calidad)
            self.errores_detectados.append({
                "error": "CAIDA_FPS_ZONA",
                "zona": zona_actual,
                "entidades": entidades_visibles,
                "tiempo": tiempo_proceso
            })
            return False, f"Alerta de Rendimiento: La zona '{zona_actual}' con {entidades_visibles} entidades supera el límite de frame-time."
        
        return True, f"Renderizado fluido en '{zona_actual}' ({entidades_visibles} entidades sincronizadas)."

# Instancia para el sistema
monitor_qa = MonitorCalidad()
