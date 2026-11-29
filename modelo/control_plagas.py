"""Tipo especializado de producto de control para el manejo de plagas."""

from modelo.producto_control import ProductoControl


class ControlPlagas(ProductoControl):
    """Producto de control fitosanitario destinado al control de plagas."""

    def __init__(
        self,
        registro_ica: str,
        nombre: str,
        frecuencia_aplicacion: str,
        valor: float,
        periodo_carencia: int,
    ) -> None:
        """Inicializa el producto y establece su periodo de carencia."""
        # La clase base valida los atributos compartidos por todos los productos.
        super().__init__(registro_ica, nombre, frecuencia_aplicacion, valor)
        self.periodo_carencia = periodo_carencia

    @property
    def periodo_carencia(self) -> int:
        return self._periodo_carencia

    @periodo_carencia.setter
    def periodo_carencia(self, dias: int) -> None:
        # Se admite cero días, pero no valores negativos ni booleanos.
        if isinstance(dias, bool) or not isinstance(dias, int) or dias < 0:
            raise ValueError("El periodo de carencia es obligatorio y debe ser un entero mayor o igual a 0.")
        self._periodo_carencia = dias

    def __repr__(self) -> str:
        """Incluye los atributos heredados y el periodo de carencia."""
        return (
            f"ControlPlagas("
            f"registro_ica={self._registro_ica!r}, "
            f"nombre={self._nombre!r}, "
            f"frecuencia_aplicacion={self._frecuencia_aplicacion!r}, "
            f"valor={self._valor}, "
            f"periodo_carencia={self._periodo_carencia})"
        )