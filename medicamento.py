from datetime import datetime

class Medicamento:
    """
    Representa un medicamento dentro del sistema de stock.
    """

    def __init__(self, id_medicamento, nombre, cantidad, fecha_caducidad):
        # Validación de cantidad
        """
        Inicializa un objeto de la clase Medicamento con los parámetros
        proporcionados. Valida que la cantidad sea no negativa y que la
        fecha de caducidad tenga formato YYYY-MM-DD.

        :param id_medicamento: El identificador único del medicamento.
        :param nombre: El nombre del medicamento.
        :param cantidad: La cantidad del medicamento en stock.
        :param fecha_caducidad: La fecha de caducidad del medicamento en formato YYYY-MM-DD.
        :raises ValueError: Si la cantidad es negativa o la fecha no tiene formato YYYY-MM-DD.
        """
        if int(cantidad) < 0:
            raise ValueError("La cantidad no puede ser negativa")
        # NOTA A REVISAR: que la candidad sea un int y no un string

        # Validación de fecha (formato YYYY-MM-DD)
        try:
            datetime.strptime(fecha_caducidad, "%Y-%m-%d")
        except ValueError:
            raise ValueError("La fecha debe tener formato YYYY-MM-DD")

        self.id_medicamento = id_medicamento
        self.nombre = nombre
        self.cantidad = int(cantidad)
        self.fecha_caducidad = fecha_caducidad

    def mostrar_info(self):
        """
        Devuelve la información del medicamento en una sola línea legible.
        """
        return f"{self.id_medicamento} | {self.nombre} | {self.cantidad} | {self.fecha_caducidad}"
