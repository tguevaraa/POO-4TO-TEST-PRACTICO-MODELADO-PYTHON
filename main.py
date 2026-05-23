from modelo.persona import persona
from modelo.turno import turno
from modelo.caja_atencion import CajaAtencion

def main():
    caja = CajaAtencion()
    personas= [ persona("Juan"),
                persona("Maria"),
                persona("Pedro"),
                persona("Ana"),
                persona("Luis")]
    
    print("Agregando personas a la caja de atención...")

    for p in personas:
        caja.agregar_persona(p)
        print(f"Persona {p.nombre} agregada a la caja de atención.")

    while not caja.esta_vacia():
        p = caja.atender_persona()
        print(f"Atendiendo a {p.nombre}...")
        if not caja.esta_vacia():
            proximo = caja.proximo_turno()
            print(f"Próximo turno: {proximo.nombre}")
        else:
            print("No hay más personas en la caja de atención.")

if __name__ == "__main__":
    main()