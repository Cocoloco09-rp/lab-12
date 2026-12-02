"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""
from producto import Producto
from pedido import Pedido


def main():
    producto1 = Producto("Teclado mecánico", 85.00)
    producto2 = Producto("Mouse inalámbrico", 35.50)

    pedido = Pedido("Ana García")
    pedido.agregar_producto(producto1)
    pedido.agregar_producto(producto2)

    print(f"Total calculado: ${pedido.calcular_total():.2f}")
    print("-" * 30)
    print(pedido.mostrar_resumen())


if __name__ == "__main__":
    main()