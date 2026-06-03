"""
Enumeración de estados de cita médica.

[HU-12] Gestión de estados de cita
RN-12.1: El flujo típico es: PROGRAMADA → EN_CURSO → COMPLETADA
RN-12.2: Desde PROGRAMADA se puede ir a CANCELADA o NO_ASISTIO
RN-12.4: El estado es mutable (único atributo mutable de Cita)
"""

from enum import Enum


class EstadoCita(Enum):
    """Enumeración que representa los posibles estados de una cita médica."""

    PROGRAMADA = ("PROGRAMADA", "Cita programada y confirmada")
    EN_CURSO = ("EN_CURSO", "Cita en curso")
    COMPLETADA = ("COMPLETADA", "Cita completada exitosamente")
    CANCELADA = ("CANCELADA", "Cita cancelada")
    NO_ASISTIO = ("NO_ASISTIO", "Paciente no asistió")

    def __init__(self, codigo: str, descripcion: str):
        self._codigo = codigo
        self._descripcion = descripcion

    @property
    def codigo(self) -> str:
        """Retorna el código del estado."""
        return self._codigo

    def get_descripcion(self) -> str:
        """Retorna la descripción completa del estado de la cita."""
        return self._descripcion

    def __str__(self) -> str:
        return self._codigo

    def __repr__(self) -> str:
        return f"EstadoCita.{self.name}"