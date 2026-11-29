"""Superclase común para los productos de control agrícola."""


class ProductoControl:
    """Superclase que representa un producto de control agrícola."""

    def __init__(
        self,
        registro_ica: str,
        nombre: str,
        frecuencia_aplicacion: str,
        valor: float,
    ) -> None:
        """Inicializa los datos requeridos para un producto de control."""
        # Los setters validan los valores y guardan cada dato en su atributo privado.
        self.registro_ica = registro_ica
        self.nombre = nombre
        self.frecuencia_aplicacion = frecuencia_aplicacion
        self.valor = valor

    @staticmethod
    def _validar_texto(valor: str, nombre_campo: str) -> str:
        """Rechaza textos vacíos y elimina espacios sobrantes al inicio y al final."""
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(f"El campo '{nombre_campo}' es obligatorio y debe ser texto no vacío.")
        return valor.strip()

    @property
    def registro_ica(self) -> str:
        """Código de registro ICA del producto."""
        return self._registro_ica

    @registro_ica.setter
    def registro_ica(self, valor: str) -> None:
        """Valida el registro y evita almacenar espacios externos."""
        self._registro_ica = self._validar_texto(valor, "registro_ica")

    @property
    def nombre(self) -> str:
        """Nombre comercial del producto."""
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        self._nombre = self._validar_texto(valor, "nombre")

    @property
    def frecuencia_aplicacion(self) -> str:
        """Frecuencia recomendada para aplicar el producto."""
        return self._frecuencia_aplicacion

    @frecuencia_aplicacion.setter
    def frecuencia_aplicacion(self, valor: str) -> None:
        self._frecuencia_aplicacion = self._validar_texto(valor, "frecuencia_aplicacion")

    @property
    def valor(self) -> float:
        """Precio del producto, almacenado como número decimal."""
        return self._valor

    @valor.setter
    def valor(self, monto: float) -> None:
        # bool es una subclase de int, por eso se rechaza explícitamente.
        if isinstance(monto, bool) or not isinstance(monto, (int, float)) or monto <= 0:
            raise ValueError("El valor del producto es obligatorio y debe ser un número mayor a 0.")
        # Unifica los valores enteros y decimales en el mismo tipo interno.
        self._valor = float(monto)

    def __repr__(self) -> str:
        """Devuelve una representación útil para inspección y depuración."""
        return (
            f"{self.__class__.__name__}("
            f"registro_ica={self._registro_ica!r}, "
            f"nombre={self._nombre!r}, "
            f"frecuencia_aplicacion={self._frecuencia_aplicacion!r}, "
            f"valor={self._valor})"
        )