"""Tipo especializado de producto de control para fertilización."""

from datetime import date, datetime
from modelo.producto_control import ProductoControl


class ControlFertilizante(ProductoControl):
    """Producto de control agrícola destinado a la fertilización."""

    def __init__(
        self,
        registro_ica: str,
        nombre: str,
        frecuencia_aplicacion: str,
        valor: float,
        fecha_ultima_aplicacion: date,
    ) -> None:
        """Inicializa el fertilizante y registra su última aplicación."""
        # Reutiliza las validaciones comunes antes de validar el dato específico.
        super().__init__(registro_ica, nombre, frecuencia_aplicacion, valor)
        self.fecha_ultima_aplicacion = fecha_ultima_aplicacion

    @property
    def fecha_ultima_aplicacion(self) -> date:
        return self._fecha_ultima_aplicacion

    @fecha_ultima_aplicacion.setter
    def fecha_ultima_aplicacion(self, fecha: date) -> None:
        # datetime también es date, pero aquí se requiere solo el día de aplicación.
        if not isinstance(fecha, date) or isinstance(fecha, datetime):
            raise ValueError("La fecha de última aplicación es obligatoria y debe ser de tipo 'datetime.date'.")
        self._fecha_ultima_aplicacion = fecha

    def __repr__(self) -> str:
        """Incluye los atributos heredados y la fecha propia del fertilizante."""
        return (
            f"ControlFertilizante("
            f"registro_ica={self._registro_ica!r}, "
            f"nombre={self._nombre!r}, "
            f"frecuencia_aplicacion={self._frecuencia_aplicacion!r}, "
            f"valor={self._valor}, "
            f"fecha_ultima_aplicacion={self._fecha_ultima_aplicacion!r})"
        )