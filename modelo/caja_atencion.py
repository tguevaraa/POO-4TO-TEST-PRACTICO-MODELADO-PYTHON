from modelo.turno import turno 
class CajaAtencion:
    def __init__(self):
        self.turno = turno()

    def agregar_persona(self, persona):
        self.turno.push(persona)
    
    def atender_persona(self):
        return self.turno.pop()
    
    def esta_vacia(self):
        return self.turno.isEmpty()
    
    def proximo_turno(self):
        if self.esta_vacia():
            return None
        return self.turno._elementos[0]
    