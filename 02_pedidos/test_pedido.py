"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""
import unittest
from producto import Producto
from pedido import Pedido


class TestPedido(unittest.TestCase):
    def test_total_dos_productos(self):
        pedido = Pedido("Carlos Ruiz")
        pedido.agregar_producto(Producto("Monitor", 200.00))
        pedido.agregar_producto(Producto("Cable HDMI", 15.00))

        self.assertEqual(pedido.calcular_total(), 215.00)

    def test_pedido_vacio(self):
        pedido = Pedido("Laura Méndez")
        self.assertEqual(pedido.calcular_total(), 0)

    def test_rechazo_tipo_incorrecto(self):
        pedido = Pedido("Pedro Soto")
        with self.assertRaises(TypeError):
            pedido.agregar_producto("Esto no es un Producto")

    def test_producto_precio_invalido(self):
        with self.assertRaises(ValueError):
            Producto("Producto gratis", 0)
        with self.assertRaises(ValueError):
            Producto("Producto negativo", -10.0)


if __name__ == "__main__":
    unittest.main()