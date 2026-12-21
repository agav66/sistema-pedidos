class ErrorNegocio(Exception):
    """Excepción base para errores de reglas de negocio del sistema."""
    pass


class StockInsuficienteError(ErrorNegocio):
    """Se lanza cuando no hay inventario suficiente para un pedido."""
    pass


class DatoInvalidoError(ErrorNegocio):
    """Se lanza cuando un precio, cantidad o campo no cumple las reglas."""
    pass