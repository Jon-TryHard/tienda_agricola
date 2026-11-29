"""Pruebas unitarias de herencia y validación de los productos agrícolas."""

import unittest
from datetime import date, datetime
from modelo import Antibiotico, ControlFertilizante, ControlPlagas, ProductoControl


class TestProductos(unittest.TestCase):
    """Agrupa las comprobaciones de los distintos tipos de productos."""

    def test_herencia_control_plagas(self) -> None:
        """Comprueba que el control de plagas hereda y conserva sus datos."""
        plaguicida = ControlPlagas(
            registro_ica="ICA-1020",
            nombre="Insecticida X",
            frecuencia_aplicacion="Cada 15 días",
            valor=45000,
            periodo_carencia=10,
        )
        self.assertIsInstance(plaguicida, ProductoControl)
        self.assertEqual(plaguicida.registro_ica, "ICA-1020")
        self.assertEqual(plaguicida.periodo_carencia, 10)
        self.assertEqual(plaguicida.valor, 45000.0)

    def test_herencia_control_fertilizante(self) -> None:
        """Comprueba la relación de herencia y el atributo de fecha propio."""
        fecha_aplicacion = date(2026, 11, 10)
        fertilizante = ControlFertilizante(
            registro_ica="ICA-3040",
            nombre="Fertilizante NPK",
            frecuencia_aplicacion="Cada 30 días",
            valor=62500.5,
            fecha_ultima_aplicacion=fecha_aplicacion,
        )
        self.assertIsInstance(fertilizante, ProductoControl)
        self.assertEqual(fertilizante.fecha_ultima_aplicacion, fecha_aplicacion)

    def test_validacion_atributos_obligatorios_producto_control(self) -> None:
        """Verifica que los campos compartidos y específicos rechazan valores inválidos."""
        # Cada caso provoca un error distinto: texto obligatorio, precio, días y tipo de fecha.
        with self.assertRaises(ValueError):
            ControlPlagas("", "Nombre", "Cada 15 días", 10000, 5)
        with self.assertRaises(ValueError):
            ControlPlagas("ICA-1", "   ", "Cada 15 días", 10000, 5)
        with self.assertRaises(ValueError):
            ControlPlagas("ICA-1", "Nombre", "Cada 15 días", 0, 5)
        with self.assertRaises(ValueError):
            ControlPlagas("ICA-1", "Nombre", "Cada 15 días", 10000, -1)
        with self.assertRaises(ValueError):
            ControlFertilizante("ICA-2", "Fert", "Cada 30 días", 20000, datetime.now())

    def test_creacion_antibiotico_y_bordes_dosis(self) -> None:
        """Verifica que ambos extremos permitidos de dosis se aceptan."""
        ant_min = Antibiotico("Oxitetraciclina", 400, "bovinos", 38000)
        ant_max = Antibiotico("Amoxicilina", 600, "Porcinos", 52000)
        self.assertEqual(ant_min.tipo_animal, "Bovinos")
        self.assertEqual(ant_min.dosis, 400.0)
        self.assertEqual(ant_max.dosis, 600.0)

    def test_validacion_antibiotico_fuera_de_reglas(self) -> None:
        """Comprueba los límites de dosis, las especies permitidas y los datos obligatorios."""
        with self.assertRaises(ValueError):
            Antibiotico("Penicilina", 399.9, "Bovinos", 30000)
        with self.assertRaises(ValueError):
            Antibiotico("Penicilina", 600.1, "Caprinos", 30000)
        with self.assertRaises(ValueError):
            Antibiotico("Penicilina", 500, "Equinos", 30000)
        with self.assertRaises(ValueError):
            Antibiotico("", 500, "Porcinos", 30000)
        with self.assertRaises(ValueError):
            Antibiotico("Penicilina", 500, "Porcinos", -5000)


if __name__ == "__main__":
    unittest.main()