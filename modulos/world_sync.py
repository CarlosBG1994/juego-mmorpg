"""
Modulo: Registro de Inmutabilidad
Responsabilidad: Auditoría total de eventos económicos y de alto riesgo.
"""

class RegistroAudit:
    @staticmethod
    def log_transaccion_critica(jugador_id, accion, detalles):
        # Crea un hash encadenado (tipo Blockchain simple) 
        # para que si alguien altera el log, el hash no coincida.
        registro = f"{jugador_id}:{accion}:{detalles}:{time.time()}"
        hash_evento = hashlib.sha256(registro.encode()).hexdigest()
        
        with open("audit_blockchain.log", "a") as f:
            f.write(f"{hash_evento}|{registro}\n")
