from datetime import datetime


# Esta función se encarga de guardar los eventos importantes del sistema.
def registrar_evento(mensaje):
    try:
        # Aquí se abre el archivo de logs en modo agregar.
        with open("eventos.log", "a", encoding="utf-8") as archivo:
            fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            archivo.write(f"[EVENTO] {fecha} - {mensaje}\n")

    except Exception:
        # Aquí se evita que el programa se detenga si falla el archivo de logs.
        pass


# Esta función se encarga de guardar los errores que ocurren en el sistema.
def registrar_error(mensaje):
    try:
        # Aquí se abre el archivo de logs en modo agregar.
        with open("eventos.log", "a", encoding="utf-8") as archivo:
            fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            archivo.write(f"[ERROR] {fecha} - {mensaje}\n")

    except Exception:
        # Aquí se evita que el programa se detenga si falla el archivo de logs.
        pass
    # Esta función se encarga de guardar advertencias del sistema.
def registrar_advertencia(mensaje):
    try:
        with open("eventos.log", "a", encoding="utf-8") as archivo:
            fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            archivo.write(f"[WARNING] {fecha} - {mensaje}\n")

    except Exception:
        pass
    