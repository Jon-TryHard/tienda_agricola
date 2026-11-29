"""Pruebas unitarias de clientes, facturas y reglas de facturación."""

import sys
from pathlib import Path
# Permite ejecutar las pruebas desde esta carpeta encontrando el paquete del proyecto.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import unittest
from datetime import date
from modelo import (
    Antibiotico,
    Cliente,
    ControlFertilizante,
    ControlPlagas,
    Factura,
)


class TestFacturacion(unittest.TestCase):
    """Agrupa los escenarios de composición y validación de facturas."""

    def setUp(self) -> None:
        """Prepara un cliente y productos reutilizables para cada prueba."""
        self.cliente = Cliente(nombre="Carlos Pérez", cedula="1088123456")
        self.plaguicida = ControlPlagas(
            registro_ica="ICA-9981",
            nombre="FumigaMax",
            frecuencia_aplicacion="Cada 15 días",
            valor=40000,
            periodo_carencia=12,
        )
        self.fertilizante = ControlFertilizante(
            registro_ica="ICA-5542",
            nombre="AbonoForte",
            frecuencia_aplicacion="Cada 30 días",
            valor=55000,
            fecha_ultima_aplicacion=date(2026, 10, 20),
        )
        self.antibiotico = Antibiotico(
            nombre="Gentamicina",
            dosis=500,
            tipo_animal="Bovinos",
            precio=35000,
        )

    def test_composicion_factura_y_calculo_total(self) -> None:
        """Comprueba que la factura conserva artículos y suma sus precios."""
        factura = Factura(fecha=date(2026, 11, 27))
        factura.agregar_producto_control(self.plaguicida)
        factura.agregar_producto_control(self.fertilizante)
        factura.agregar_antibiotico(self.antibiotico)

        self.assertEqual(len(factura.productos_control), 2)
        self.assertEqual(len(factura.antibioticos), 1)
        self.assertEqual(factura.valor_total, 130000.0)

    def test_historial_multiples_facturas_por_cliente(self) -> None:
        """Verifica que el historial guarda más de una factura con sus totales."""
        factura_1 = Factura(fecha=date(2026, 11, 1))
        factura_1.agregar_producto_control(self.plaguicida)

        factura_2 = Factura(fecha=date(2026, 11, 27))
        factura_2.agregar_producto_control(self.fertilizante)
        factura_2.agregar_antibiotico(self.antibiotico)

        self.cliente.agregar_factura(factura_1)
        self.cliente.agregar_factura(factura_2)

        # Comprueba el historial completo y el total calculado de cada factura.
        self.assertEqual(len(self.cliente.facturas), 2)
        self.assertEqual(self.cliente.facturas[0].valor_total, 40000.0)
        self.assertEqual(self.cliente.facturas[1].valor_total, 90000.0)

    def test_validaciones_cliente_y_factura(self) -> None:
        """Comprueba que los modelos rechazan datos vacíos y tipos incorrectos."""
        with self.assertRaises(ValueError):
            Cliente("", "12345")
        with self.assertRaises(ValueError):
            Cliente("Ana", "")
        with self.assertRaises(ValueError):
            Factura(None)  # Prueba intencional con una fecha inválida.

        factura = Factura(fecha=date(2026, 11, 27))
        with self.assertRaises(TypeError):
            factura.agregar_producto_control(self.antibiotico)  # Intenta agregar un tipo incorrecto.
        with self.assertRaises(TypeError):
            factura.agregar_antibiotico(self.plaguicida)  # Intenta agregar un tipo incorrecto.
        with self.assertRaises(TypeError):
            self.cliente.agregar_factura("factura_invalida")  # Intenta agregar un dato que no es Factura.


if __name__ == "__main__":
    unittest.main()