# ASIR System Manager v0.1

Herramienta de consola hecha en Python para administrar, consultar información y monitorizar un equipo Linux desde un menú interactivo.

## Requisitos

- Sistema operativo Linux (utiliza comandos como `clear`, `ip`, `free`, `df` y `ping`).
- Python 3

## Librerías utilizadas

- **`os`**: Permite interactuar con el sistema operativo para limpiar la pantalla, gestionar rutas de archivos, verificar la existencia de directorios y consultar propiedades del sistema (`os.uname()`, `os.cpu_count()`, etc.).
- **`subprocess`**: Se emplea para lanzar comandos del sistema de forma segura desde Python (como `ip a`, `free -h`, `df -h` y `ping`) y capturar tanto sus salidas estándar como sus errores.
- **`shutil`**: Utilizada para operaciones avanzadas de archivos, tales como la copia de archivos con o sin metadatos (`shutil.copy`, `shutil.copy2`), la consulta del espacio en disco (`shutil.disk_usage`) y la compresión de carpetas en formato ZIP (`shutil.make_archive`).

## Estructura del proyecto

- `main.py`: Archivo principal que arranca el menú general.
- `menu1.py`: Opciones de información del sistema y gestión básica de carpetas.
- `menu2.py`: Opciones para copiar archivos, ver espacio en disco y crear copias en ZIP.
- `menu3.py`: Opciones de monitorización de red, memoria y almacenamiento.
- `laboratorio/`: Carpeta de trabajo donde se buscan los archivos de prueba y se guardan los resultados en `laboratorio/salidas`.

## Instalación

Abre una terminal y ejecuta:

```bash
git clone https://github.com/aelimer509/ASIR_System_Manager
```

## Cómo ejecutarlo

Abre una terminal en la carpeta del proyecto y ejecuta:

```bash
python3 main.py
```

## Funcionalidades principales

1. **Información del sistema (`menu1.py`)**
   - Muestra el nombre del equipo, el sistema operativo y el número de CPUs lógicas.
   - Muestra el directorio de trabajo actual.
   - Lista el contenido de la carpeta `laboratorio`.
   - Crea carpetas de prueba dentro de `laboratorio/salidas`.

2. **Gestión de archivos y copias (`menu2.py`)**
   - Copia `laboratorio/ejemplo.txt` a `laboratorio/salidas` (de forma normal o conservando metadatos).
   - Muestra el espacio total, usado y libre del disco en GiB.
   - Genera un archivo `.zip` con el contenido de `laboratorio` dentro de `laboratorio/salidas`.

3. **Monitorización del equipo (`menu3.py`)**
   - Muestra las interfaces de red y sus direcciones IP (`ip a`).
   - Consulta el uso de memoria RAM (`free -h`).
   - Consulta el espacio de los sistemas de archivos montados (`df -h`).
   - Comprueba la conexión con el servidor `192.168.50.10` mediante `ping`.