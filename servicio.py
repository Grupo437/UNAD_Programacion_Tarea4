from abc import ABC, abstractmethod
from excepciones import ErrorServicio
from logger import registrar_evento, registrar_error


# Esta clase abstracta representa un servicio general de la empresa.
# Aquí se definen los datos y métodos que compartirán todos los servicios.
class Servicio(ABC):
    def __init__(self, nombre, precio_base):
        try:
            # Aquí se validan los datos principales del servicio.
            self.validar_nombre(nombre)
            self.validar_precio(precio_base)

            self._nombre = nombre
            self._precio_base = float(precio_base)
            self._disponible = True

            registrar_evento(f"Servicio creado correctamente: {self._nombre}")

        except ErrorServicio as error:
            registrar_error(f"Error al crear servicio: {error}")
            raise

    # Aquí se valida que el nombre del servicio no esté vacío.
    def validar_nombre(self, nombre):
        if nombre is None or nombre.strip() == "":
            raise ErrorServicio("El nombre del servicio no puede estar vacío.")

    # Aquí se valida que el precio sea mayor que cero.
    def validar_precio(self, precio):
        try:
            precio = float(precio)

            if precio <= 0:
                raise ErrorServicio("El precio del servicio debe ser mayor que cero.")

        except ValueError as error:
            raise ErrorServicio("El precio del servicio debe ser numérico.") from error

    # Aquí se obtiene el nombre del servicio.
    def obtener_nombre(self):
        return self._nombre

    # Aquí se obtiene el precio base del servicio.
    def obtener_precio_base(self):
        return self._precio_base

    # Aquí se revisa si el servicio está disponible.
    def esta_disponible(self):
        return self._disponible

    # Aquí se cambia la disponibilidad del servicio.
    def cambiar_disponibilidad(self, disponible):
        self._disponible = disponible

    # Aquí se simula la sobrecarga del cálculo del costo mediante parámetros opcionales.
    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        try:
            if duracion <= 0:
                raise ErrorServicio("La duración debe ser mayor que cero.")

            subtotal = self._precio_base * duracion
            valor_impuesto = subtotal * impuesto
            valor_descuento = subtotal * descuento
            total = subtotal + valor_impuesto - valor_descuento

            return total

        except TypeError as error:
            raise ErrorServicio("La duración, impuesto y descuento deben ser valores numéricos.") from error

    # Este método será implementado por las clases hijas.
    @abstractmethod
    def describir_servicio(self):
        pass

    # Este método será sobrescrito por las clases hijas si lo necesitan.
    @abstractmethod
    def validar_parametros(self):
        pass


# Esta clase representa el servicio de reserva de salas.
class ReservaSala(Servicio):
    def __init__(self, nombre, precio_base, capacidad):
        self._capacidad = capacidad
        super().__init__(nombre, precio_base)

    # Aquí se validan los parámetros propios de la sala.
    def validar_parametros(self):
        if self._capacidad <= 0:
            raise ErrorServicio("La capacidad de la sala debe ser mayor que cero.")

    # Aquí se describe el servicio de reserva de sala.
    def describir_servicio(self):
        return (
            f"Servicio: {self._nombre} | "
            f"Tipo: Reserva de sala | "
            f"Capacidad: {self._capacidad} personas | "
            f"Precio base: {self._precio_base}"
        )


# Esta clase representa el servicio de alquiler de equipos.
class AlquilerEquipo(Servicio):
    def __init__(self, nombre, precio_base, tipo_equipo):
        self._tipo_equipo = tipo_equipo
        super().__init__(nombre, precio_base)

    # Aquí se validan los parámetros propios del equipo.
    def validar_parametros(self):
        if self._tipo_equipo is None or self._tipo_equipo.strip() == "":
            raise ErrorServicio("El tipo de equipo no puede estar vacío.")

    # Aquí se describe el servicio de alquiler de equipo.
    def describir_servicio(self):
        return (
            f"Servicio: {self._nombre} | "
            f"Tipo: Alquiler de equipo | "
            f"Equipo: {self._tipo_equipo} | "
            f"Precio base: {self._precio_base}"
        )


# Esta clase representa el servicio de asesoría especializada.
class AsesoriaEspecializada(Servicio):
    def __init__(self, nombre, precio_base, area):
        self._area = area
        super().__init__(nombre, precio_base)

    # Aquí se validan los parámetros propios de la asesoría.
    def validar_parametros(self):
        if self._area is None or self._area.strip() == "":
            raise ErrorServicio("El área de asesoría no puede estar vacía.")

    # Aquí se describe el servicio de asesoría especializada.
    def describir_servicio(self):
        return (
            f"Servicio: {self._nombre} | "
            f"Tipo: Asesoría especializada | "
            f"Área: {self._area} | "
            f"Precio base: {self._precio_base}"
        )