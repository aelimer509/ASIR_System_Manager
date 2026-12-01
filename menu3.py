import subprocess
import os
def mostrar_menu():
    while True:
        os.system("clear")
        print("=====================================")
        print("  Menú de Monitorización del Equipo  ")
        print("=====================================")
        print("1. Consultar interfaces de red y direcciones IP")
        print("2. Consultar memoria RAM disponible")
        print("3. Consultar espacio en sistemas de archivos montados")
        print("4. Comprobar conectividad con el servidor (192.168.50.10)")
        print("0. Volver al menú principal")
        opcion=str(input("Deme una opción: "))
        print("")
        match opcion:
            case "1":
                print("Mostrando todas las interfaces de red:")
                interfaces=subprocess.run(
                    ["ip","a"],
                    capture_output=True,
                    text=True
                )
                if interfaces.returncode == 0:
                    print(interfaces.stdout)
                else:
                    print(f"Error al ejecutar el comando ip a: {interfaces.stderr}")
                input("Pulse enter para continuar: ")
            case "2":
                print("Mostrando uso de memoria")
                memoria=subprocess.run(
                    ["free","-h"],
                    capture_output=True,
                    text=True
                )
                if memoria.returncode == 0:
                    print(memoria.stdout)
                else:
                    print(f"Error al ejecutar el comando free -h: {memoria.stderr}")
                input("Pulse enter para continuar: ")
            case "3":
                print("Mostrando uso de almacenamiento:")
                disco=subprocess.run(
                    ["df","-h"],
                    capture_output=True,
                    text=True
                )
                if disco.returncode == 0:
                    print(disco.stdout)
                else:
                    print(f"Error al ejecutar el comando df -h: {disco.stderr}")
                input("Pulse enter para continuar: ")
            case "4":
                print("Comprobando la conectividad con 192.168.50.10")
                ping=subprocess.run(
                    ["ping","-c","2","-W","1","192.168.50.10"],
                    capture_output=True,
                    text=True
                )
                if ping.returncode == 0:
                    print("Conectividad establecida con 192.168.50.10")
                else:
                    print(f"No hay conectividad con 192.168.50.10 {ping.stderr}")
                input("Pulse enter para continuar: ")
            case "0":
                break
            case _:
                print("Opción no válida")
                input("Pulse enter para continuar: ")