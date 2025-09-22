from perro import Perro
from gato import Gato

if __name__ == "__main__":
    # Instanciando 4 tipos de perros
    perro1 = Perro(nombre="Boby", raza="Labrador", color="Marrón", ojo_color="Negro", altura=60, anchura=20, peso=30)
    perro2 = Perro(nombre="Max", raza="Bulldog", color="Blanco", ojo_color="Marrón", altura=40, anchura=25, peso=25)
    perro3 = Perro(nombre="Luna", raza="Poodle", color="Gris", ojo_color="Azul", altura=35, anchura=15, peso=10)
    perro4 = Perro(nombre="Rocky", raza="Pastor Alemán", color="Negro y Marrón", ojo_color="Miel", altura=65, anchura=22, peso=35)

    # Llamando a varias funciones de la clase Perro
    for perro in [perro1, perro2, perro3, perro4]:
        print("Nombre:", perro.nombre())
        print("Raza:", perro.raza())
        print("Color:", perro.color())
        print("Color de ojos:", perro.ojo_color())
        print("Altura:", perro.altura())
        print("Anchura:", perro.anchura())
        print("Peso:", perro.peso())
        print("-" * 30)