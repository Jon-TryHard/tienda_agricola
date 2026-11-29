"""Modelo del cliente y su historial de facturas."""

from modelo.factura import Factura


class Cliente:
    """Cliente habitual de la tienda agrícola con historial de facturas."""

    def __init__(self, nombre: str, cedula: str) -> None:
        """Inicializa los datos básicos y crea un historial vacío."""
        self.nombre = nombre
        self.cedula = cedula
        self._facturas: list[Factura] = []

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("El nombre del cliente es obligatorio y debe ser texto no vacío.")
        # Se conserva el dato sin espacios accidentales en los extremos.
        self._nombre = valor.strip()

    @property
    def cedula(self) -> str:
        return self._cedula

    @cedula.setter
    def cedula(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("La cédula del cliente es obligatoria y debe ser texto no vacío.")
        self._cedula = valor.strip()

    @property
    def facturas(self) -> tuple[Factura, ...]:
        """Devuelve el historial como tupla para impedir cambios externos a la lista."""
        return tuple(self._facturas)

    def agregar_factura(self, factura: Factura) -> None:
        """Asocia una factura válida al historial del cliente."""
        if not isinstance(factura, Factura):
            raise TypeError("Debe proporcionar una instancia válida de Factura.")
        self._facturas.append(factura)

    def __repr__(self) -> str:
        """Resume los datos del cliente sin expandir el contenido de cada factura."""
        return (
            f"Cliente("
            f"nombre={self._nombre!r}, "
            f"cedula={self._cedula!r}, "
            f"facturas={len(self._facturas)})"
        )