# Esta clase representa un error general del sistema.
class ErrorSistema(Exception):
    pass


# Esta clase representa errores relacionados con los clientes.
class ErrorCliente(ErrorSistema):
    pass


# Esta clase representa errores relacionados con los servicios.
class ErrorServicio(ErrorSistema):
    pass


# Esta clase representa errores relacionados con las reservas.
class ErrorReserva(ErrorSistema):
    pass