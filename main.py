from os import system
import menu1
import menu2
import menu3

def menu_principal():
    # Limpiamos la pantalla del usuario antes de mostrar el menú usando la función system de la librería os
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
# Bucle principal del menu
while True:
    # Match-case para evaluar la opción elegida por el usuario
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