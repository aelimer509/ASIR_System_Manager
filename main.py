from os import system
import menu1
import menu2
import menu3

def menu_principal():
    system("clear")
    print("====================================")
    print("      ASIR SYSTEM MANAGER v0.1      ")
    print("====================================")
    print("1. Información del sistema")
    print("2. Gestión de archivos y copias")
    print("3. Monitorización del equipo")
    print("0. Salir")
    opcion=str(input("Deme una opción: "))
    return opcion

while True:
    match menu_principal():
        case "1":
            menu1.mostrar_menu()
        case "2":
            menu2.mostrar_menu()
        case "3":
            menu3.mostrar_menu()
        case "0":
            print("Hasta pronto")
            break
        case _:
            print("Opción no válida")
            input("Pulse enter para continuar: ")