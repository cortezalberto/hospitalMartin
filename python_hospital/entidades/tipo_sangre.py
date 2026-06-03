"""
Enumeración de tipos sanguíneos.

[HU-04] Registro de pacientes con tipo de sangre
RN-04.1: Cada paciente tiene un tipo de sangre específico
"""

from enum import Enum


class TipoSangre(Enum):
    """Enumeración que representa los tipos sanguíneos del sistema ABO y Rh."""

    A_POSITIVO = ("A+", "A Positivo")
    A_NEGATIVO = ("A-", "A Negativo")
    B_POSITIVO = ("B+", "B Positivo")
    B_NEGATIVO = ("B-", "B Negativo")
    AB_POSITIVO = ("AB+", "AB Positivo")
    AB_NEGATIVO = ("AB-", "AB Negativo")
    O_POSITIVO = ("O+", "O Positivo")
    O_NEGATIVO = ("O-", "O Negativo")

    def __init__(self, codigo: str, descripcion: str):
        self._codigo = codigo
        self._descripcion = descripcion

    @property
    def codigo(self) -> str:
        """Retorna el código del tipo sanguíneo (ej: A+, O-)."""
        return self._codigo

    def get_descripcion(self) -> str:
        """Retorna la descripción completa del tipo sanguíneo."""
        return self._descripcion

    def __str__(self) -> str:
        return self._codigo

    def __repr__(self) -> str:
        return f"TipoSangre.{self.name}"