class Persona:
    def __init__(self, nombre, edad):
       self.nombre = nombre
       self.edad = edad
    def mostrar(self):
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)

if __name__ == "__main__":
    persona1 = Persona("Juan", 25)
    persona2 = Persona("maría", 30)
    persona1.mostrar()
    persona2.mostrar()