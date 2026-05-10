from excepciones import ErrorReserva
from logger import registrar_evento, registrar_error


# Esta clase representa una reserva realizada por un cliente.
# Aquí se une el cliente con el servicio, la duración y el estado.
class Reserva:
    def __init__(self, cliente, servicio, duracion):
        try:
            # Aquí se validan los datos antes de crear la reserva.
            self.validar_cliente(cliente)
            self.validar_servicio(servicio)
            self.validar_duracion(duracion)

            self.__cliente = cliente
            self.__servicio = servicio
            self.__duracion = duracion
            self.__estado = "Pendiente"

            registrar_evento(
                f"Reserva creada para el cliente {self.__cliente.obtener_nombre()}"
            )

        except ErrorReserva as error:
            registrar_error(f"Error al crear reserva: {error}")
            raise

    # Aquí se valida que exista un cliente.
    def validar_cliente(self, cliente):
        if cliente is None:
            raise ErrorReserva("La reserva debe tener un cliente válido.")

    # Aquí se valida que exista un servicio.
    def validar_servicio(self, servicio):
        if servicio is None:
            raise ErrorReserva("La reserva debe tener un servicio válido.")

        if not servicio.esta_disponible():
            raise ErrorReserva("El servicio no se encuentra disponible.")

    # Aquí se valida que la duración sea mayor que cero.
    def validar_duracion(self, duracion):
        try:
            duracion = float(duracion)

            if duracion <= 0:
                raise ErrorReserva("La duración de la reserva debe ser mayor que cero.")

        except ValueError as error:
            raise ErrorReserva("La duración de la reserva debe ser numérica.") from error

    # Aquí se confirma la reserva.
    def confirmar_reserva(self):
        try:
            if self.__estado == "Cancelada":
                raise ErrorReserva("No se puede confirmar una reserva cancelada.")

            self.__estado = "Confirmada"
            registrar_evento(
                f"Reserva confirmada para {self.__cliente.obtener_nombre()}"
            )

            return "Reserva confirmada correctamente."

        except ErrorReserva as error:
            registrar_error(f"Error al confirmar reserva: {error}")
            raise

    # Aquí se cancela la reserva.
    def cancelar_reserva(self):
        try:
            if self.__estado == "Cancelada":
                raise ErrorReserva("La reserva ya se encuentra cancelada.")

            self.__estado = "Cancelada"
            registrar_evento(
                f"Reserva cancelada para {self.__cliente.obtener_nombre()}"
            )

            return "Reserva cancelada correctamente."

        except ErrorReserva as error:
            registrar_error(f"Error al cancelar reserva: {error}")
            raise

    # Aquí se procesa la reserva y se calcula el costo.
    def procesar_reserva(self):
        try:
            if self.__estado != "Confirmada":
                raise ErrorReserva("La reserva debe estar confirmada para poder procesarse.")

            total = self.__servicio.calcular_costo(self.__duracion, impuesto=0.19)

        except ErrorReserva as error:
            registrar_error(f"Error al procesar reserva: {error}")
            raise

        except Exception as error:
            registrar_error(f"Error inesperado al procesar reserva: {error}")
            raise ErrorReserva("Ocurrió un error inesperado al procesar la reserva.") from error

        else:
            registrar_evento(
                f"Reserva procesada correctamente para {self.__cliente.obtener_nombre()}"
            )

            return (
                f"Reserva procesada correctamente | "
                f"Cliente: {self.__cliente.obtener_nombre()} | "
                f"Servicio: {self.__servicio.obtener_nombre()} | "
                f"Total: {total}"
            )

        finally:
            registrar_evento("Finalizó el intento de procesamiento de una reserva.")

    # Aquí se obtiene el estado actual de la reserva.
    def obtener_estado(self):
        return self.__estado

    # Aquí se muestra la información general de la reserva.
    def mostrar_informacion(self):
        return (
            f"Cliente: {self.__cliente.obtener_nombre()} | "
            f"Servicio: {self.__servicio.obtener_nombre()} | "
            f"Duración: {self.__duracion} horas | "
            f"Estado: {self.__estado}"
        )