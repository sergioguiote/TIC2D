from modulo_funciones import *

def menu():
    opcion = 1
    while opcion != 0:
        mostrar_menu()
        opcion = int(input("Introduzca una opcion: "))
        print("Opcion selecionada", opcion)
        if opcion == 1:
            print(menu_sumar())
        elif opcion == 2:
            print(menu_multiplicar())
        elif opcion == 3:
            print(menu_iva())
        elif option== 4:
            print(menu_iva_incluido())

def menu_sumar():
    a = int(input("Introduce a:"))
    b = int(input("Introduce b:"))
    return sumar(a, b)

def menu_multiplicar():
    a = int(input("Introduce a:"))
    b = int(input("Introduce b:"))
    return multiplicar(a, b)

def menu_iva():
    a = int(input("Introduce la cantidad:"))
    return iva(a)
def menu_iva_incluido():
    a = int(input("Introduce la cantidad:"))
    return iva_incluido(a)
def menu_raiz(numero):

if __name__ == "__main__":
    menu()