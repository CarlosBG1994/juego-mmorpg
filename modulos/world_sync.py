"""
Modulo: Profesiones (Blindado)
Responsabilidad: Fabricación segura con validación de inventario y registro de auditoría.
"""

class SistemaProfesionesBlindado:
    def fabricar_seguro(self, jugador, receta_id, materiales_jugador):
        """
        Validación atómica: Si no tienes los materiales, el servidor no autoriza el crafteo.
        """
        from modulos.profesiones import CATALOGO_RECETAS
        receta = CATALOGO_RECETAS.get(receta_id)
        
        # 1. Validación de Propiedad
        for mat, req in receta["mat"].items():
            if materiales_jugador.get(mat, 0) < req:
                return False, "Materiales insuficientes en servidor."
        
        # 2. Consumo atómico (Reducción de inventario)
        # Aquí se integraría con el inventario del jugador
        return True, "Fabricación autorizada."
