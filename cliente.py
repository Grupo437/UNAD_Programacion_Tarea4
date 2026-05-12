from excepciones import ErrorCliente
from logger import registrar_evento, registrar_error, registrar_advertencia


# Esta clase representa a los clientes del sistema.
# Aquí se aplican validaciones básicas y encapsulación de datos.
class Cliente:
    def __init__(self, nombre, documento, correo):
        try:
            # Aquí se validan los datos antes de guardarlos.
            self.validar_nombre(nombre)
            self.validar_documento(documento)
            self.validar_correo(correo)

            self.__nombre = nombre
            self.__documento = documento
            self.__correo = correo

            registrar_evento(f"Cliente creado correctamente: {self.__nombre}")

        except ErrorCliente as error:
            registrar_error(f"Error al crear cliente: {error}")
            raise

    # Aquí se valida que el nombre no esté vacío.
    def validar_nombre(self, nombre):
        if nombre is None or nombre.strip() == "":
            registrar_advertencia("Se intentó registrar un cliente sin nombre.")
            raise ErrorCliente("El nombre del cliente no puede estar vacío.")

    # Aquí se valida que el documento sea numérico.
    def validar_documento(self, documento):
        if documento is None or str(documento).strip() == "":
            raise ErrorCliente("El documento del cliente no puede estar vacío.")

        if not str(documento).isdigit():
            raise ErrorCliente("El documento del cliente solo debe contener números.")

    # Aquí se valida que el correo tenga una estructura básica.
    def validar_correo(self, correo):
        if correo is None or correo.strip() == "":
            raise ErrorCliente("El correo del cliente no puede estar vacío.")

        if "@" not in correo or "." not in correo:
            raise ErrorCliente("El correo del cliente no tiene un formato válido.")

    # Aquí se obtiene el nombre del cliente.
    def obtener_nombre(self):
        return self.__nombre

    # Aquí se obtiene el documento del cliente.
    def obtener_documento(self):
        return self.__documento

    # Aquí se obtiene el correo del cliente.
    def obtener_correo(self):
        return self.__correo

    # Aquí se muestra la información básica del cliente.
    def mostrar_informacion(self):
        return (
            f"Cliente: {self.__nombre} | "
            f"Documento: {self.__documento} | "
            f"Correo: {self.__correo}"
        )