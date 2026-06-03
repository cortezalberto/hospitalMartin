"""
Clase Sala para representar espacios físicos del hospital.

[HU-06] Gestión de salas
RN-06.1: La sala pertenece exclusivamente a un departamento
RN-06.2: El número de sala es inmutable
RN-06.3: El tipo de sala es descriptivo y no afecta funcionalidad
"""

from typing import List, Optional, TYPE_CHECKING, Any
from pydantic import BaseModel, ConfigDict, Field, field_validator

if TYPE_CHECKING:
    from .departamento import Departamento
    from .cita import Cita


class Sala(BaseModel):
    """
    Representa un espacio físico del hospital donde se realizan consultas médicas.

    Attributes:
        numero: Número identificador único de la sala
        tipo: Tipo de sala (consulta, cirugía, emergencia, etc.)
        departamento: Departamento al que pertenece la sala
        citas: Lista de citas programadas en esta sala
    """

    model_config = ConfigDict(arbitrary_types_allowed=True, validate_assignment=True)

    numero: str = Field(..., min_length=1, frozen=True)   # RN-06.2: inmutable
    tipo: str = Field(..., min_length=1)
    departamento: Optional[Any] = Field(default=None, exclude=True)  # Departamento
    citas: List[Any] = Field(default_factory=list, exclude=True)  # List[Cita]

    @field_validator('numero', 'tipo')
    @classmethod
    def validar_string(cls, v: str) -> str:
        """Valida y limpia strings."""
        if not v or not v.strip():
            raise ValueError("El campo no puede ser nulo ni vacío")
        return v.strip()

    def set_departamento(self, departamento: 'Departamento') -> None:
        """
        Establece el departamento de la sala (relación bidireccional).

        [HU-06] RN-06.1: La sala pertenece exclusivamente a un departamento

        Args:
            departamento: Departamento al que pertenece la sala
        """
        self.departamento = departamento

    def add_cita(self, cita: 'Cita') -> None:
        """
        Agrega una cita a la sala.

        Args:
            cita: Cita médica a agregar
        """
        if cita and cita not in self.citas:
            self.citas.append(cita)

    def get_citas(self) -> List['Cita']:
        """Retorna una copia de la lista de citas (inmutable)."""
        return self.citas.copy()

    def get_departamento(self) -> 'Departamento':
        """Retorna el departamento al que pertenece la sala."""
        if self.departamento is None:
            raise ValueError("La sala no tiene un departamento asignado")
        return self.departamento

    def __str__(self) -> str:
        dept_nombre = self.departamento.nombre if self.departamento else "Sin departamento"
        return (
            f"Sala{{numero='{self.numero}', tipo='{self.tipo}', "
            f"departamento='{dept_nombre}'}}"
        )

    def __repr__(self) -> str:
        return f"Sala(numero='{self.numero}', tipo='{self.tipo}')"

    def __hash__(self) -> int:
        """Hash basado en número de sala."""
        return hash(self.numero)

    def __eq__(self, other) -> bool:
        """Igualdad basada en número de sala."""
        if not isinstance(other, Sala):
            return False
        return self.numero == other.numero