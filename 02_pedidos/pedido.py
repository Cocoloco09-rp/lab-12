"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""
from producto import Producto


class Pedido:
    def __init__(self, cliente: str):
        self.cliente = cliente
        self._productos = []

    def agregar_producto(self, producto: Producto) -> None:
        if not isinstance(producto, Producto):
            raise TypeError("Solo se pueden agregar objetos de tipo Producto.")
        self._productos.append(producto)

    def calcular_total(self) -> float:
        return sum(producto.precio for producto in self._productos)

    def mostrar_resumen(self) -> str:
        lineas = [f"Cliente: {self.cliente}", "Productos:"]
        if not self._productos:
            lineas.append("  (Pedido vacío)")
        else:
            for producto in self._productos:
                lineas.append(f"  - {producto.mostrar_info()}")
        lineas.append(f"Total: ${self.calcular_total():.2f}")
        return "\n".join(lineas)