"""Cálculo y composición de facturas de la tienda agrícola."""

from datetime import date, datetime
from modelo.antibiotico import Antibiotico
from modelo.producto_control import ProductoControl


class Factura:
    """Pedido o factura compuesta por los productos adquiridos en la tienda."""

    def __init__(self, fecha: date) -> None:
        """Inicializa una factura con fecha válida y listas de productos vacías."""
        self.fecha = fecha
        self._productos_control: list[ProductoControl] = []
        self._antibioticos: list[Antibiotico] = []
        self._valor_total: float = 0.0

    @property
    def fecha(self) -> date:
        return self._fecha

    @fecha.setter
    def fecha(self, valor: date) -> None:
        # datetime hereda de date, pero la factura requiere una fecha sin hora.
        if not isinstance(valor, date) or isinstance(valor, datetime):
            raise ValueError("La fecha de la factura es obligatoria y debe ser de tipo 'datetime.date'.")
        self._fecha = valor

    @property
    def productos_control(self) -> tuple[ProductoControl, ...]:
        """Devuelve los productos de control incluidos en la factura."""
        return tuple(self._productos_control)

    @property
    def antibioticos(self) -> tuple[Antibiotico, ...]:
        """Devuelve los antibióticos incluidos en la factura."""
        return tuple(self._antibioticos)

    @property
    def valor_total(self) -> float:
        """Recalcula el total para reflejar posibles cambios en los productos."""
        return self.calcular_total()

    def agregar_producto_control(self, producto: ProductoControl) -> None:
        """Agrega un producto de control y actualiza el importe total."""
        if not isinstance(producto, ProductoControl):
            raise TypeError("Debe proporcionar una instancia válida de ProductoControl.")
        self._productos_control.append(producto)
        # Mantiene el valor interno sincronizado después de cada modificación.
        self.calcular_total()

    def agregar_antibiotico(self, antibiotico: Antibiotico) -> None:
        """Agrega un antibiótico y actualiza el importe total."""
        if not isinstance(antibiotico, Antibiotico):
            raise TypeError("Debe proporcionar una instancia válida de Antibiotico.")
        self._antibioticos.append(antibiotico)
        self.calcular_total()

    def calcular_total(self) -> float:
        """Suma ambos tipos de productos y redondea el total a dos decimales."""
        # Cada tipo de producto usa un atributo distinto para representar su precio.
        total_control = sum(producto.valor for producto in self._productos_control)
        total_antibioticos = sum(antibiotico.precio for antibiotico in self._antibioticos)
        self._valor_total = round(total_control + total_antibioticos, 2)
        return self._valor_total

    def __repr__(self) -> str:
        """Muestra un resumen de la factura útil para inspección."""
        return (
            f"Factura("
            f"fecha={self._fecha!r}, "
            f"productos_control={len(self._productos_control)}, "
            f"antibioticos={len(self._antibioticos)}, "
            f"valor_total={self._valor_total})"
        )