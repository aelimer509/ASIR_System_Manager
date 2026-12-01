#Menú de Archivos y Copias
import shutil
import os
def mostrar_menu():
    while True:
        os.system("clear")
        print("====================================")
        print("     Menú de Gestión de Archivos    ")
        print("====================================")
        print("1. Copiar 'ejemplo.txt' a 'laboratorio/salidas'")
        print("2. Copiar 'ejemplo.txt' a 'laboratorio/salidas' conservando metadatos")
        print("3. Consultar espacio en disco (total, usado, libre en GiB)")
        print("4. Crear archivo ZIP desde una carpeta en 'laboratorio/salidas'")
        print("0. Volver al menú / Salir")
        opcion=str(input("Deme una opción: ")).strip()
        print("")
        match opcion:
            case "1":
                print("Copiar achivo")
                origen=os.path.join("laboratorio","ejemplo.txt")
                destino=os.path.join("laboratorio","salidas")
                os.makedirs(destino, exist_ok=True) # Con "exist_ok=True" si salidas no existe, lo crea. Similar en bash a "mkdir -p carpeta"
                
                if os.path.exists(origen):
                    try:
                        shutil.copy(origen,destino)
                        print(f"Archivo copiado con éxito a {destino}")
                    except Exception:
                        print("No se pudo copiar el archivo")
                else:
                    print(f"El archivo de origen {origen} no existe")
                input("Pulse enter para continuar...")
            case "2":
                print("Copiar achivo con metadatos")
                origen=os.path.join("laboratorio","ejemplo.txt")
                destino=os.path.join("laboratorio","salidas")
                os.makedirs(destino, exist_ok=True) # Con "exist_ok=True" si salidas no existe, lo crea. Similar en bash a "mkdir -p carpeta"
                
                if os.path.exists(origen):
                    try:
                        shutil.copy2(origen,destino)
                        print(f"Archivo copiado con éxito a {destino}")
                    except Exception:
                        print("No se pudo copiar el archivo")
                else:
                    print(f"El archivo de origen {origen} no existe")
                input("Pulse enter para continuar...")
            case "3":
                print("Consultar el espacio total, utilizado y libre en GiB")
                ruta_objetivo="laboratorio"
                uso_disco=shutil.disk_usage(ruta_objetivo) # Almacena una tupla con nombres que contiene tres valores "total", "used" y "free"
                # Convertimos a GiB dividiendo entre 1024 elevado a 3
                total_gib = uso_disco.total / (1024**3)
                usado_gib = uso_disco.used / (1024**3)
                libre_gib = uso_disco.free / (1024**3)
                print(f"Total: {total_gib:.2f} GiB")
                print(f"Usado: {usado_gib:.2f} GiB")
                print(f"Libre: {libre_gib:.2f} GiB")
                input("Pulse enter para continuar...")
            case "4":
                print("Crear archivo ZIP")
                try:
                    # Preparamos una carpeta de prueba dentro de salidas para comprimir
                    carpeta_salidas=os.path.join("laboratorio","salidas")
                    carpeta_prueba = os.path.join(carpeta_salidas,"carpeta_prueba")
                    os.makedirs(carpeta_prueba, exist_ok=True)
                    # El archivo ZIP se guarda en salidas, pero fuera de la carpeta que se comprime
                    shutil.make_archive(carpeta_prueba,"zip","laboratorio")
                    print(f"Archivo ZIP creado en: {carpeta_prueba}.zip")
                except Exception:
                    print(f"No se pudo crear el archivo ZIP")
                input("Pulse enter para continuar...")
            case "0":
                break
            case _:
                print("Opción no válida")
                input("Pulse enter para continuar...")
        
            