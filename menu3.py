# Menú de Monitorización del Equipo
import subprocess
from os import system
def mostrar_menu():
    while True:
        system("clear")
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
		        # Usamos subprocess, para ejecutar comandos de bash dentro de python
                interfaces=subprocess.run(
		            # Indicamos separados por coma, primero el comando y luego cada parámetro
                    # ip con parámetro a para mostrar todas las interfaces y su información
                    ["ip","a"],
		            # Capturamos la salida
                    capture_output=True,
		            # La capturamos en formato de texto, ya que por defecto la captura en binario
                    text=True
                )
		        # Si el código de salida del comando es 0 (éxito), mostramos por pantalla el contenido del canal de salida estándar
                if interfaces.returncode == 0:
                    print(interfaces.stdout)
		        # De lo contrario, si es 1 (error), mostramos por pantalla el contenido del canal de salida de errores para mostrar el error técnico
                else:
                    print(f"Error al ejecutar el comando ip a: {interfaces.stderr}")
                input("Pulse enter para continuar: ")
            case "2":
                print("Mostrando uso de memoria")
                # free con parámetro -h para obtener el uso de memoria en formato legible por el usuario
                memoria=subprocess.run(["free","-h"],capture_output=True,text=True)
                if memoria.returncode == 0:
                    print(memoria.stdout)
                else:
                    print(f"Error al ejecutar el comando free -h: {memoria.stderr}")
                input("Pulse enter para continuar: ")
            case "3":
                print("Mostrando uso de almacenamiento:")
                disco=subprocess.run(["df","-h"],capture_output=True,text=True)
                # df con parámetro -h para obtener el uso del disco en formato legible por el usuario
                if disco.returncode == 0:
                    print(disco.stdout)
                else:
                    print(f"Error al ejecutar el comando df -h: {disco.stderr}")
                input("Pulse enter para continuar: ")
            case "4":
                print("Comprobando la conectividad con 192.168.50.10")
                # ping enviando 2 paquetes (-c 2) con un tiempo de espera de 1 segundo (-W 1) a la ip 192.168.50.10
                ping=subprocess.run(["ping","-c","2","-W","1","192.168.50.10"],capture_output=True,text=True)
                if ping.returncode == 0:
                    print("Conectividad establecida con 192.168.50.10")
                else:
                    print(f"No hay conectividad con 192.168.50.10. Error: {ping.stderr}")
                input("Pulse enter para continuar: ")
            case "0":
                break
            case _:
                print("Opción no válida")
                input("Pulse enter para continuar: ")