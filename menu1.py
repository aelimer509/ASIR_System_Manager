#Menú de información del sistema
import os
import subprocess
def mostrar_menu():
    while True:
        os.system("clear")
        print("=====================================")
        print("   Menú de Información del Sistema"   )
        print("=====================================")
        print("1. Mostrar el nombre del equipo, el tipo de sistema operativo y el número de CPU lógicas.")
        print("2. Mostrar el directorio de trabajo actual")
        print("3. Listar contenido de la carpeta 'laboratorio'")
        print("4. Crear directorio de prueba en 'laboratorio/salidas'")
        print("0. Volver al menú")
        opcion=str(input("Deme una opcion: ")).strip()
        print("")
        match opcion:
            case "1":
                print("Información del Sistema:")
                # Capturamos en la variable info el vector indexado que aporta os.uname()
                info=os.uname()
                # Mostramos el segundo valor con el hostname del equipo
                print(f"Nombre del equipo -> {info[1]}")
                # Mostramos el primer valor con el tipo sistema operativo
                print(f"Tipo de Sistema Operativo -> {info[0]}")
                print(f"Número de CPU lógicas -> {os.cpu_count()}")
                input("Pulse enter para continuar...")
            case "2":
                print(f"Directorio de trabajo actual -> {os.getcwd()}")
                input("Pulse enter para continuar...")
            case "3":
                print("Contenido de la carpeta 'laboratorio': ")
                print(f"{os.listdir('laboratorio')}")
                input("Pulse enter para continuar...")
            case "4":
                print("Creando Directorio de Prueba")
		        # Solicitamos el nombre del directorio a crear al usuario
                ndir=str(input("Deme el nombre del directorio a crear: ")).strip()
		        # Creamos la ruta de la carpeta a a crear con os.path.join
                ruta_carpeta=os.path.join("laboratorio","salidas",ndir)
		        # Comprobamos si la ruta existe, para notificar al usuario si se da el caso
                if os.path.exists(ruta_carpeta):
                    print(f"El directorio especificado {ndir} ya existe")
                else:
			        # Si no existe, creamos la carpeta con try para control de errores
                    try:
                        os.makedirs(ruta_carpeta)
                        print(f"Directorio {ndir} creado con éxito en la ruta {ruta_carpeta}")
			        # Si da alguna clase de error (ej. permisos), notificamos al usuario por pantalla
                    except Exception:
                        print(f"Ocurrió un error al crear la carpeta")
                input("Pulse enter para continuar...")
            case "0":
                break
            case _:
                print("Opción no válida")
                input("Pulse enter para continuar...")