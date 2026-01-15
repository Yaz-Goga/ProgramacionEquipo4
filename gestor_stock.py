from datetime import datetime
from medicamento import Medicamento

class GestorStock:
    """
    Gestiona una lista de medicamentos y operaciones sobre el stock.
    """

    def __init__(self):
        """
        Constructor de la clase GestorStock.
        Inicializa la lista de medicamentos vacia.
        """
        self.medicamentos = []

    def cargar_datos(self, archivo="actividad3_stock_medicamentos.csv"):
        """
        Carga los medicamentos desde un archivo CSV.
        """
        with open(archivo, "r", encoding="utf-8") as f:
            lineas = f.readlines()

        # Saltamos la cabecera
        for linea in lineas[1:]:
            datos = linea.strip().split(",")
            if len(datos) == 4:
                med = Medicamento(datos[0], datos[1], datos[2], datos[3])
                self.medicamentos.append(med)

    def buscar_recursivo(self, id_medicamento):
        """
        Búsqueda recursiva de un medicamento por ID.
        Devuelve una tupla con los datos y el número de llamadas recursivas.
        """

        def _buscar(indice, llamadas):
            if indice >= len(self.medicamentos):
                return None, llamadas

            if self.medicamentos[indice].id_medicamento == id_medicamento:
                med = self.medicamentos[indice]
                return (
                    med.id_medicamento,
                    med.nombre,
                    med.cantidad,
                    med.fecha_caducidad,
                    llamadas
                )

            return _buscar(indice + 1, llamadas + 1)

        return _buscar(0, 1)

    def actualizar_cantidad(self, id_medicamento, nueva_cantidad):
        """
        Actualiza la cantidad de stock de un medicamento.
        """
        resultado = self.buscar_recursivo(id_medicamento)
        if resultado[0] is None:
            return False

        for med in self.medicamentos:
            if med.id_medicamento == id_medicamento:
                if nueva_cantidad < 0:
                    raise ValueError("La cantidad no puede ser negativa")
                med.cantidad = nueva_cantidad
                return True

    def eliminar_caducados(self):
        """
        Elimina medicamentos cuya fecha de caducidad sea anterior a la actual.
        """
        hoy = datetime.now().date()
        self.medicamentos = [
            med for med in self.medicamentos
            if datetime.strptime(med.fecha_caducidad, "%Y-%m-%d").date() >= hoy
        ]

    def guardar_datos(self, archivo="actividad3_stock_medicamentos.csv"):
        """
        Sobrescribe el archivo CSV con los datos actuales.
        """
        with open(archivo, "w", encoding="utf-8") as f:
            f.write("id_medicamento,nombre,cantidad,fecha_caducidad\n")
            for med in self.medicamentos:
                f.write(
                    f"{med.id_medicamento},{med.nombre},{med.cantidad},{med.fecha_caducidad}\n"
                )
