"""
Clase HistoriaClinica para registro médico de pacientes.

[HU-05] Historia clínica
RN-05.1: El número de historia es único e inmutable (HC-{DNI}-{AÑO})
RN-05.2: Solo se pueden agregar registros, no eliminar
RN-05.3: Cada registro debe ser no vacío
RN-05.4: La fecha de creación no puede modificarse
"""

from datetime import datetime
from typing import List, TYPE_CHECKING, Any
from pydantic import BaseModel, ConfigDict, Field, field_validator

if TYPE_CHECKING:
    from .paciente import Paciente


class HistoriaClinica(BaseModel):
    """
    Representa el historial médico completo de un paciente.

    El número de historia se genera automáticamente con el formato HC-{DNI}-{AÑO}.

    Attributes:
        numero_historia: Identificador único (formato HC-{DNI}-{AÑO})
        paciente: Paciente propietario de esta historia
        fecha_creacion: Fecha y hora de creación (inmutable)
        diagnosticos: Lista de diagnósticos médicos
        tratamientos: Lista de tratamientos aplicados
        alergias: Lista de alergias conocidas
    """

    model_config = ConfigDict(arbitrary_types_allowed=True, validate_assignment=True)

    numero_historia: str = Field(..., min_length=1, frozen=True)   # RN-05.2: inmutable
    paciente: Any  # 'Paciente' - se usa Any por referencia circular
    fecha_creacion: datetime = Field(default_factory=datetime.now)
    diagnosticos: List[str] = Field(default_factory=list)
    tratamientos: List[str] = Field(default_factory=list)
    alergias: List[str] = Field(default_factory=list)

    @field_validator('numero_historia')
    @classmethod
    def validar_numero_historia(cls, v: str) -> str:
        """Valida el formato del número de historia."""
        if not v or not v.strip():
            raise ValueError("El número de historia no puede ser nulo ni vacío")

        # Validar formato del número de historia HC-{DNI}-{AÑO}
        if not v.startswith("HC-"):
            raise ValueError(
                f"El número de historia '{v}' debe comenzar con 'HC-'"
            )
        return v

    @classmethod
    def generar_numero_historia(cls, dni: str) -> str:
        """
        Genera un número de historia único con el formato HC-{DNI}-{AÑO}.

        Args:
            dni: DNI del paciente

        Returns:
            Número de historia generado

        Example:
            >>> HistoriaClinica.generar_numero_historia("12345678")
            'HC-12345678-2025'
        """
        anio_actual = datetime.now().year
        return f"HC-{dni}-{anio_actual}"

    def agregar_diagnostico(self, diagnostico: str) -> None:
        """
        Agrega un nuevo diagnóstico a la historia clínica.

        [HU-05] RN-05.2: Solo se pueden agregar registros, no eliminar
        [HU-05] RN-05.3: Cada registro debe ser no vacío

        Args:
            diagnostico: Diagnóstico médico a agregar

        Raises:
            ValueError: Si el diagnóstico es nulo o vacío
        """
        if not diagnostico or not diagnostico.strip():
            raise ValueError("El diagnóstico no puede ser nulo ni vacío")

        self.diagnosticos.append(diagnostico.strip())

    def agregar_tratamiento(self, tratamiento: str) -> None:
        """
        Agrega un nuevo tratamiento a la historia clínica.

        Args:
            tratamiento: Tratamiento médico a agregar

        Raises:
            ValueError: Si el tratamiento es nulo o vacío
        """
        if not tratamiento or not tratamiento.strip():
            raise ValueError("El tratamiento no puede ser nulo ni vacío")

        self.tratamientos.append(tratamiento.strip())

    def agregar_alergia(self, alergia: str) -> None:
        """
        Agrega una nueva alergia a la historia clínica.

        Args:
            alergia: Alergia a agregar

        Raises:
            ValueError: Si la alergia es nula o vacía
        """
        if not alergia or not alergia.strip():
            raise ValueError("La alergia no puede ser nula ni vacía")

        self.alergias.append(alergia.strip())

    def get_diagnosticos(self) -> List[str]:
        """Retorna una copia de la lista de diagnósticos (inmutable)."""
        return self.diagnosticos.copy()

    def get_tratamientos(self) -> List[str]:
        """Retorna una copia de la lista de tratamientos (inmutable)."""
        return self.tratamientos.copy()

    def get_alergias(self) -> List[str]:
        """Retorna una copia de la lista de alergias (inmutable)."""
        return self.alergias.copy()

    def __str__(self) -> str:
        return (
            f"HistoriaClinica{{numero='{self.numero_historia}', "
            f"paciente='{self.paciente.nombre_completo}', "
            f"fechaCreacion={self.fecha_creacion.strftime('%Y-%m-%d %H:%M:%S')}}}"
        )

    def __repr__(self) -> str:
        return (
            f"HistoriaClinica(numero_historia='{self.numero_historia}', "
            f"paciente={self.paciente.dni}, "
            f"diagnosticos={len(self.diagnosticos)}, "
            f"tratamientos={len(self.tratamientos)}, "
            f"alergias={len(self.alergias)})"
        )