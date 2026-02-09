import math

def mostrar_menu():
    print("Menu principal:")
    print("\t1) Sumar a + b")
    print("\t2) Multiplicar a * b")
    print("\t3) Iva de una cantidad")
    print("\t4) Iva incluido de una cantidad")
    print("\t5) Raiz")
    print("\t0) Salir")

def sumar( a, b ):
    return a + b

def multiplicar( a, b ):
    return a * b

def iva(cantidad):
    return cantidad * 0.21

def iva_incluido(cantidad):
    return cantidad * 1.21

def raiz(numero):
    return math.sqrt(numero)

if __name__ == "__main__":
    mostrar_menu()
    print(sumar(4,5))
    print(iva(100))
    print(iva_incluido(100))
    print(raiz(4))