"""
Clase Hospital - entidad central del sistema.

[HU-01] Gestión de hospital
RN-01.1: El nombre del hospital es obligatorio
RN-01.2: La dirección debe ser válida y no vacía
RN-01.3: El teléfono debe seguir un formato específico
"""

from typing import List
from pydantic import BaseModel, ConfigDict, Field, field_validator

from .departamento import Departamento
from .paciente import Paciente


class Hospital(BaseModel):
    """
    Representa un hospital con sus departamentos y pacientes.

    Es la entidad contenedora principal del sistema que agrupa
    departamentos especializados y pacientes registrados.

    Attributes:
        nombre: Nombre del hospital
        direccion: Dirección física del hospital
        telefono: Número de teléfono de contacto
        departamentos: Lista de departamentos del hospital
        pacientes: Lista de pacientes registrados
    """

    model_config = ConfigDict(arbitrary_types_allowed=True, validate_assignment=True)

    nombre: str = Field(..., min_length=1)
    direccion: str = Field(..., min_length=1)
    telefono: str = Field(..., min_length=1)
    departamentos: List[Departamento] = Field(default_factory=list, exclude=True)
    pacientes: List[Paciente] = Field(default_factory=list, exclude=True)

    @field_validator('nombre', 'direccion', 'telefono')
    @classmethod
    def validar_string(cls, v: str) -> str:
        """Valida y limpia strings."""
        if not v or not v.strip():
            raise ValueError("El campo no puede ser nulo ni vacío")
        return v.strip()

    def agregar_departamento(self, departamento: Departamento) -> None:
        """
        Agrega un departamento al hospital (relación bidireccional).

        Args:
            departamento: Departamento a agregar

        Raises:
            ValueError: Si el departamento es nulo
        """
        if not departamento:
            raise ValueError("El departamento no puede ser nulo")

        # [HU-02] RN-02.4: el nombre del departamento debe ser único dentro del hospital
        existente = next((d for d in self.departamentos if d.nombre == departamento.nombre), None)
        if existente is not None and existente is not departamento:
            raise ValueError(
                f"Ya existe un departamento con el nombre '{departamento.nombre}' en este hospital"
            )

        if departamento not in self.departamentos:
            self.departamentos.append(departamento)
            departamento.set_hospital(self)

    def agregar_paciente(self, paciente: Paciente) -> None:
        """
        Registra un paciente en el hospital (relación bidireccional).

        Args:
            paciente: Paciente a registrar

        Raises:
            ValueError: Si el paciente es nulo
        """
        if not paciente:
            raise ValueError("El paciente no puede ser nulo")

        # [HU-04] RN-04.1: el DNI del paciente debe ser único en el sistema
        existente = next((p for p in self.pacientes if p.dni == paciente.dni), None)
        if existente is not None and existente is not paciente:
            raise ValueError(f"Ya existe un paciente registrado con DNI '{paciente.dni}'")

        # [HU-04] RN-04.3: un paciente solo puede estar registrado en un hospital a la vez
        if paciente.hospital is not None and paciente.hospital is not self:
            raise ValueError("El paciente ya está registrado en otro hospital")

        if paciente not in self.pacientes:
            self.pacientes.append(paciente)
            paciente.set_hospital(self)

    def get_departamentos(self) -> List[Departamento]:
        """Retorna una copia de la lista de departamentos (inmutable)."""
        return self.departamentos.copy()

    def get_pacientes(self) -> List[Paciente]:
        """Retorna una copia de la lista de pacientes (inmutable)."""
        return self.pacientes.copy()

    def esta_operativo(self) -> bool:
        """
        [HU-01] RN-01.4: el hospital necesita al menos un departamento (con al menos
        una sala) para operar.

        Returns:
            True si hay al menos un departamento y todos están operativos.
        """
        return len(self.departamentos) > 0 and all(d.esta_operativo() for d in self.departamentos)

    def __str__(self) -> str:
        return (
            f"Hospital{{nombre='{self.nombre}', direccion='{self.direccion}', "
            f"telefono='{self.telefono}'}}"
        )

    def __repr__(self) -> str:
        return (
            f"Hospital(nombre='{self.nombre}', "
            f"departamentos={len(self.departamentos)}, "
            f"pacientes={len(self.pacientes)})"
        )