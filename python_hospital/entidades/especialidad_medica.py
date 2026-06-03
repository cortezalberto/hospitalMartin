"""
Enumeración de especialidades médicas.

[HU-02] Gestión de departamentos por especialidades
[HU-03] Registro de médicos con especialidad
RN-02.1: La especialidad del departamento es inmutable
RN-03.2: La especialidad del médico debe coincidir con la del departamento
"""

from enum import Enum


class EspecialidadMedica(Enum):
    """Enumeración que representa las especialidades médicas disponibles en el hospital."""

    CARDIOLOGIA = ("CARD", "Cardiología")
    NEUROLOGIA = ("NEUR", "Neurología")
    PEDIATRIA = ("PED", "Pediatría")
    TRAUMATOLOGIA = ("TRAUMA", "Traumatología")
    GINECOLOGIA = ("GINE", "Ginecología")
    UROLOGIA = ("URO", "Urología")
    OFTALMOLOGIA = ("OFTAL", "Oftalmología")
    DERMATOLOGIA = ("DERM", "Dermatología")
    PSIQUIATRIA = ("PSI", "Psiquiatría")
    MEDICINA_GENERAL = ("MEDGEN", "Medicina General")
    CIRUGIA_GENERAL = ("CIRGEN", "Cirugía General")
    ANESTESIOLOGIA = ("ANES", "Anestesiología")

    def __init__(self, codigo: str, descripcion: str):
        self._codigo = codigo
        self._descripcion = descripcion

    @property
    def codigo(self) -> str:
        """Retorna el código corto de la especialidad."""
        return self._codigo

    def get_descripcion(self) -> str:
        """Retorna la descripción completa de la especialidad médica."""
        return self._descripcion

    def __str__(self) -> str:
        return self._descripcion

    def __repr__(self) -> str:
        return f"EspecialidadMedica.{self.name}"