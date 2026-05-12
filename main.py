from cliente import Cliente
from servicio import ReservaSala, AlquilerEquipo, AsesoriaEspecializada
from reserva import Reserva
from excepciones import ErrorCliente, ErrorServicio, ErrorReserva
from logger import registrar_evento, registrar_error


# Aquí se muestran los títulos principales del sistema.
def mostrar_titulo(texto):
    print("\n" + "=" * 70)
    print(texto)
    print("=" * 70)


# Aquí se muestra la presentación de la empresa.
def mostrar_empresa():
    mostrar_titulo("SOFTWARE FJ - Sistema Integral de Gestión de Clientes, Servicios y Reservas")


# Aquí se revisa si el usuario quiere volver.
def quiere_volver(opcion):
    return opcion == "0" or opcion == "99"


# Aquí se muestran las opciones para regresar.
def mostrar_opciones_regreso():
    print("0. Ir atrás")
    print("99. Menú principal")


# Aquí se registran clientes desde el menú.
def registrar_cliente(clientes):
    mostrar_titulo("Registrar cliente")
    mostrar_opciones_regreso()

    try:
        nombre = input("Ingrese el nombre del cliente: ")

        if quiere_volver(nombre):
            return

        documento = input("Ingrese el documento del cliente: ")

        if quiere_volver(documento):
            return

        correo = input("Ingrese el correo del cliente: ")

        if quiere_volver(correo):
            return

        cliente = Cliente(nombre, documento, correo)
        clientes.append(cliente)

        print("Cliente registrado correctamente.")
        registrar_evento(f"Cliente registrado desde el menú: {cliente.obtener_nombre()}")
        print(cliente.mostrar_informacion())

    except ErrorCliente as error:
        print("Error:", error)
        registrar_error(f"Error al registrar cliente desde menú: {error}")


# Aquí se crea un servicio desde el menú.
def crear_servicio(servicios):
    mostrar_titulo("Crear servicio")

    try:
        print("Tipos de servicio disponibles:")
        print("1. Reserva de sala")
        print("2. Alquiler de equipo")
        print("3. Asesoría especializada")
        mostrar_opciones_regreso()

        opcion = input("Seleccione una opción: ")

        if quiere_volver(opcion):
            return

        if opcion not in ["1", "2", "3"]:
            print("Opción no válida.")
            return

        nombre = input("Ingrese el nombre del servicio: ")

        if quiere_volver(nombre):
            return

        precio = input("Ingrese el precio base del servicio: ")

        if quiere_volver(precio):
            return

        if opcion == "1":
            capacidad = input("Ingrese la capacidad de la sala: ")

            if quiere_volver(capacidad):
                return

            capacidad = int(capacidad)
            servicio = ReservaSala(nombre, precio, capacidad)
            servicio.validar_parametros()

        elif opcion == "2":
            tipo_equipo = input("Ingrese el tipo de equipo: ")

            if quiere_volver(tipo_equipo):
                return

            servicio = AlquilerEquipo(nombre, precio, tipo_equipo)
            servicio.validar_parametros()

        else:
            area = input("Ingrese el área de asesoría: ")

            if quiere_volver(area):
                return

            servicio = AsesoriaEspecializada(nombre, precio, area)
            servicio.validar_parametros()

        servicios.append(servicio)

        print("Servicio creado correctamente.")
        registrar_evento(f"Servicio creado correctamente: {servicio.describir_servicio()}")
        print(servicio.describir_servicio())

    except ErrorServicio as error:
        print("Error:", error)
        registrar_error(f"Error al crear servicio: {error}")

    except ValueError:
        print("Error: El dato ingresado debe ser numérico.")
        registrar_error("Se ingresó un valor no numérico al crear servicio.")

# Aquí se muestran los clientes registrados.
def ver_clientes(clientes):
    mostrar_titulo("Clientes registrados")

    if len(clientes) == 0:
        print("No hay clientes registrados.")
        return

    for indice, cliente in enumerate(clientes):
        print(f"{indice + 1}. {cliente.mostrar_informacion()}")


# Aquí se muestran los servicios registrados.
def ver_servicios(servicios):
    mostrar_titulo("Servicios registrados")

    if len(servicios) == 0:
        print("No hay servicios registrados.")
        return

    for indice, servicio in enumerate(servicios):
        print(f"{indice + 1}. {servicio.describir_servicio()}")


# Aquí se muestran las reservas registradas.
def ver_reservas(reservas):
    mostrar_titulo("Reservas registradas")

    if len(reservas) == 0:
        print("No hay reservas registradas.")
        return

    for indice, reserva in enumerate(reservas):
        print(f"{indice + 1}. {reserva.mostrar_informacion()}")


# Aquí se crea una reserva usando un cliente y un servicio existente.
def crear_reserva(clientes, servicios, reservas):
    mostrar_titulo("Crear reserva")

    try:
        if len(clientes) == 0:
            print("Debe registrar al menos un cliente.")
            return

        if len(servicios) == 0:
            print("Debe crear al menos un servicio.")
            return

        ver_clientes(clientes)
        mostrar_opciones_regreso()

        opcion_cliente = input("Seleccione el número del cliente: ")

        if quiere_volver(opcion_cliente):
            return

        numero_cliente = int(opcion_cliente) - 1

        ver_servicios(servicios)
        mostrar_opciones_regreso()

        opcion_servicio = input("Seleccione el número del servicio: ")

        if quiere_volver(opcion_servicio):
            return

        numero_servicio = int(opcion_servicio) - 1

        duracion = input("Ingrese la duración de la reserva en horas: ")

        if quiere_volver(duracion):
            return

        cliente = clientes[numero_cliente]
        servicio = servicios[numero_servicio]

        reserva = Reserva(cliente, servicio, duracion)
        reservas.append(reserva)

        print("Reserva creada correctamente.")
        registrar_evento("Reserva creada correctamente.")
        print(reserva.mostrar_informacion())

    except IndexError:
        print("Error: La opción seleccionada no existe.")
        registrar_error("Se seleccionó una opción de reserva inexistente.")

    except ValueError:
        print("Error: Debe ingresar un número válido.")
        registrar_error("Se ingresó un valor inválido al crear reserva.")

    except ErrorReserva as error:
        print("Error:", error)
        registrar_error(f"Error al crear reserva: {error}")


# Aquí se confirma una reserva existente.
def confirmar_reserva(reservas):
    mostrar_titulo("Confirmar reserva")

    try:
        if len(reservas) == 0:
            print("No hay reservas registradas.")
            return

        ver_reservas(reservas)
        mostrar_opciones_regreso()

        opcion_reserva = input("Seleccione el número de la reserva: ")

        if quiere_volver(opcion_reserva):
            return

        numero_reserva = int(opcion_reserva) - 1

        resultado = reservas[numero_reserva].confirmar_reserva()
        print(resultado)
        registrar_evento("Reserva confirmada correctamente.")

    except IndexError:
        print("Error: La reserva seleccionada no existe.")
        registrar_error("Se intentó confirmar una reserva inexistente.")

    except ValueError:
        print("Error: Debe ingresar un número válido.")
        registrar_error("Valor inválido al confirmar reserva.")

    except ErrorReserva as error:
        print("Error:", error)
        registrar_error(f"Error al confirmar reserva: {error}")


# Aquí se cancela una reserva existente.
def cancelar_reserva(reservas):
    mostrar_titulo("Cancelar reserva")

    try:
        if len(reservas) == 0:
            print("No hay reservas registradas.")
            return

        ver_reservas(reservas)
        mostrar_opciones_regreso()

        opcion_reserva = input("Seleccione el número de la reserva: ")

        if quiere_volver(opcion_reserva):
            return

        numero_reserva = int(opcion_reserva) - 1

        resultado = reservas[numero_reserva].cancelar_reserva()
        print(resultado)
        registrar_evento("Reserva cancelada correctamente.")

    except IndexError:
        print("Error: La reserva seleccionada no existe.")
        registrar_error("Se intentó cancelar una reserva inexistente.")

    except ValueError:
        print("Error: Debe ingresar un número válido.")
        registrar_error("Valor inválido al cancelar reserva.")

    except ErrorReserva as error:
        print("Error:", error)
        registrar_error(f"Error al cancelar reserva: {error}")


# Aquí se procesa una reserva confirmada.
def procesar_reserva(reservas):
    mostrar_titulo("Procesar reserva")

    try:
        if len(reservas) == 0:
            print("No hay reservas registradas.")
            return

        ver_reservas(reservas)
        mostrar_opciones_regreso()

        opcion_reserva = input("Seleccione el número de la reserva: ")

        if quiere_volver(opcion_reserva):
            return

        numero_reserva = int(opcion_reserva) - 1

        resultado = reservas[numero_reserva].procesar_reserva()
        print(resultado)
        registrar_evento("Reserva procesada correctamente.")

    except IndexError:
        print("Error: La reserva seleccionada no existe.")
        registrar_error("Se intentó procesar una reserva inexistente.")

    except ValueError:
        print("Error: Debe ingresar un número válido.")
        registrar_error("Valor inválido al procesar reserva.")

    except ErrorReserva as error:
        print("Error:", error)
        registrar_error(f"Error al procesar reserva: {error}")


# Aquí se ejecutan pruebas automáticas para demostrar el funcionamiento del sistema.
def ejecutar_pruebas_automaticas(clientes, servicios, reservas):
    mostrar_titulo("Pruebas automáticas del sistema")

    # Operación 1: Crear un cliente válido.
    try:
        cliente1 = Cliente("Andrés Nova", "123456789", "andres@email.com")
        clientes.append(cliente1)
        print("1. Cliente válido creado correctamente.")

    except ErrorCliente as error:
        print("Error:", error)

    # Operación 2: Intentar crear un cliente inválido.
    try:
        Cliente("Laura Gómez", "ABC123", "laura@email.com")

    except ErrorCliente as error:
        print("2. Error:", error)

    # Operación 3: Crear un servicio de reserva de sala.
    try:
        servicio1 = ReservaSala("Sala de reuniones Software FJ", 50000, 10)
        servicio1.validar_parametros()
        servicios.append(servicio1)
        print("3. Servicio de sala creado correctamente.")

    except ErrorServicio as error:
        print("Error:", error)

    # Operación 4: Crear un servicio de alquiler de equipo.
    try:
        servicio2 = AlquilerEquipo("Alquiler de portátil", 30000, "Portátil")
        servicio2.validar_parametros()
        servicios.append(servicio2)
        print("4. Servicio de alquiler de equipo creado correctamente.")

    except ErrorServicio as error:
        print("Error:", error)

    # Operación 5: Crear un servicio de asesoría.
    try:
        servicio3 = AsesoriaEspecializada("Asesoría en programación", 80000, "Python")
        servicio3.validar_parametros()
        servicios.append(servicio3)
        print("5. Servicio de asesoría creado correctamente.")

    except ErrorServicio as error:
        print("Error:", error)

    # Operación 6: Intentar crear un servicio con precio inválido.
    try:
        ReservaSala("Sala pequeña", -20000, 5)

    except ErrorServicio as error:
        print("6. Error:", error)

    # Operación 7: Crear una reserva válida.
    try:
        reserva1 = Reserva(clientes[0], servicios[0], 2)
        reservas.append(reserva1)
        print("7. Reserva creada correctamente.")

    except ErrorReserva as error:
        print("Error:", error)

    # Operación 8: Confirmar una reserva.
    try:
        print("8.", reservas[0].confirmar_reserva())

    except ErrorReserva as error:
        print("Error:", error)

    # Operación 9: Procesar una reserva confirmada.
    try:
        print("9.", reservas[0].procesar_reserva())

    except ErrorReserva as error:
        print("Error:", error)

    # Operación 10: Intentar crear una reserva con duración inválida.
    try:
        Reserva(clientes[0], servicios[1], 0)

    except ErrorReserva as error:
        print("10. Error:", error)

    print("Pruebas automáticas finalizadas.")


# Aquí se muestra el menú principal del sistema.
def mostrar_menu():
    print("\nMenú principal")
    print("1. Registrar cliente")
    print("2. Crear servicio")
    print("3. Crear reserva")
    print("4. Confirmar reserva")
    print("5. Cancelar reserva")
    print("6. Procesar reserva")
    print("7. Ver clientes")
    print("8. Ver servicios")
    print("9. Ver reservas")
    print("10. Ejecutar pruebas automáticas")
    print("11. Salir")


# Esta función controla el funcionamiento principal del programa.
def main():
    clientes = []
    servicios = []
    reservas = []

    registrar_evento("Inicio del sistema Software FJ.")

    while True:
        mostrar_empresa()
        mostrar_menu()

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_cliente(clientes)

        elif opcion == "2":
            crear_servicio(servicios)

        elif opcion == "3":
            crear_reserva(clientes, servicios, reservas)

        elif opcion == "4":
            confirmar_reserva(reservas)

        elif opcion == "5":
            cancelar_reserva(reservas)

        elif opcion == "6":
            procesar_reserva(reservas)

        elif opcion == "7":
            ver_clientes(clientes)

        elif opcion == "8":
            ver_servicios(servicios)

        elif opcion == "9":
            ver_reservas(reservas)

        elif opcion == "10":
            ejecutar_pruebas_automaticas(clientes, servicios, reservas)

        elif opcion == "11":
            registrar_evento("Finalización del sistema Software FJ.")
            print("Gracias por usar el sistema de Software FJ.")
            break

        else:
            print("Opción no válida. Intente nuevamente.")

        input("\nPresione Enter para continuar...")


# Aquí se ejecuta el programa principal.
if __name__ == "__main__":
    main()
    