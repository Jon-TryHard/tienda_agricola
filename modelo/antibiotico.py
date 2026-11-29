"""Modelo de los antibióticos veterinarios disponibles en la tienda."""


class Antibiotico:
    """Medicamento antibiótico de uso veterinario para animales de granja."""

    # Valores permitidos para la dosis y las especies atendidas por el modelo.
    DOSIS_MINIMA = 400.0
    DOSIS_MAXIMA = 600.0
    TIPOS_ANIMALES_VALIDOS = ("Bovinos", "Caprinos", "Porcinos")

    def __init__(
        self,
        nombre: str,
        dosis: float,
        tipo_animal: str,
        precio: float,
    ) -> None:
        """Crea un antibiótico aplicando las reglas de validación de sus atributos."""
        self.nombre = nombre
        self.dosis = dosis
        self.tipo_animal = tipo_animal
        self.precio = precio

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("El nombre del antibiótico es obligatorio y debe ser texto no vacío.")
        self._nombre = valor.strip()

    @property
    def dosis(self) -> float:
        return self._dosis

    @dosis.setter
    def dosis(self, valor: float) -> None:
        # Se excluye bool porque Python lo considera un tipo numérico entero.
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise ValueError("La dosis es obligatoria y debe ser un valor numérico.")
        if not (self.DOSIS_MINIMA <= valor <= self.DOSIS_MAXIMA):
            raise ValueError(
                f"La dosis debe estar entre {self.DOSIS_MINIMA:g}Kg y {self.DOSIS_MAXIMA:g}Kg."
            )
        # Normaliza enteros y decimales para mantener un tipo consistente.
        self._dosis = float(valor)

    @property
    def tipo_animal(self) -> str:
        return self._tipo_animal

    @tipo_animal.setter
    def tipo_animal(self, tipo: str) -> None:
        if not isinstance(tipo, str) or not tipo.strip():
            raise ValueError("El tipo de animal es obligatorio.")
        # Acepta diferencias de espacios y mayúsculas antes de consultar la lista.
        tipo_normalizado = tipo.strip().capitalize()
        if tipo_normalizado not in self.TIPOS_ANIMALES_VALIDOS:
            opciones = ", ".join(self.TIPOS_ANIMALES_VALIDOS)
            raise ValueError(f"Tipo de animal inválido: '{tipo}'. Opciones permitidas: {opciones}.")
        self._tipo_animal = tipo_normalizado

    @property
    def precio(self) -> float:
        return self._precio

    @precio.setter
    def precio(self, monto: float) -> None:
        if isinstance(monto, bool) or not isinstance(monto, (int, float)) or monto <= 0:
            raise ValueError("El precio del antibiótico es obligatorio y debe ser mayor a 0.")
        self._precio = float(monto)

    def __repr__(self) -> str:
        """Representa los datos principales del antibiótico."""
        return (
            f"Antibiotico("
            f"nombre={self._nombre!r}, "
            f"dosis={self._dosis}, "
            f"tipo_animal={self._tipo_animal!r}, "
            f"precio={self._precio})"
        )