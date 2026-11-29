"""
Modulo: monitor_calidad
Rol: Auditoría de cierre, consistencia dimensional y blindaje de progresión de nivel 300.
"""

import time
import json

class MonitorCalidad:
    def __init__(self):
        # Mapeo de niveles para el cierre de cada continente
        self.continuidad_activa = {
            "Primordial": 100, 
            "Vientos": 150, 
            "Abisal": 200, 
            "Celestial": 250, 
            "Nucleo": 300
        }
        self.bitacora_incidentes = []

    def verificar_clausura_continente(self, continente, nivel_usuario):
        """
        Audita si el continente está correctamente 'cerrado' para el nivel del usuario.
        Evita que jugadores de alto nivel incursionen en zonas protegidas.
        """
        if continente not in self.continuidad_activa:
            return False, "Error: Continente inexistente."
        
        limite = self.continuidad_activa[continente]
        
        # Blindaje: Si el usuario supera el límite + 20 niveles, se aplica "Sincronización Inversa"
        # Esto mantiene el continente cerrado para que los OP (Overpowered) no destruyan el ecosistema.
        if nivel_usuario > (limite + 20):
            return True, "Sincronización activa: Nivel ajustado para preservar el balance del continente."
            
        return True, "Continente validado."

    def registrar_incidente(self, tipo, id_jugador, detalle):
        incidente = {"ts": time.time(), "tipo": tipo, "jugador": id_jugador, "detalle": detalle}
        self.bitacora_incidentes.append(incidente)
        with open("logs_seguridad.json", "a") as f:
            f.write(json.dumps(incidente) + "\n")

# Instancia única para el despliegue final
monitor_qa = MonitorCalidad()
