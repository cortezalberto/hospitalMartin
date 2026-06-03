"""
Clase Medico que hereda de Persona.

[HU-03] Registro de médicos
RN-03.1: La matrícula profesional es única e inmutable
RN-03.2: La especialidad del médico debe coincidir con la del departamento
RN-03.3: Un médico solo puede pertenecer a un departamento a la vez
RN-03.4: El DNI es único en el sistema
"""

from typing import List, Optional, TYPE_CHECKING, Any
from pydantic import Field

from .persona import Persona
from .matricula import Matricula
from .especialidad_medica import EspecialidadMedica

if TYPE_CHECKING:
    from .departamento import Departamento
    from .cita import Cita


class Medico(Persona):
    """
    Representa un médico del hospital.

    Extiende la clase Persona con información profesional específica:
    matrícula, especialidad y relaciones con departamentos.

    Attributes:
        nombre: Nombre del médico
        apellido: Apellido del médico
        dni: Documento Nacional de Identidad (7-8 dígitos)
        fecha_nacimiento: Fecha de nacimiento
        tipo_sangre: Tipo sanguíneo
        matricula: Matrícula profesional (formato MP-NNNNNN)
        especialidad: Especialidad médica
        departamento: Departamento al que pertenece
        citas: Lista de citas médicas programadas
    """

    matricula: Matricula
    especialidad: EspecialidadMedica
    departamento: Optional[Any] = Field(default=None, exclude=True)  # Departamento
    citas: List[Any] = Field(default_factory=list, exclude=True)  # List[Cita]

    def set_departamento(self, departamento: 'Departamento') -> None:
        """
        Establece el departamento del médico (relación bidireccional).

        [HU-03] RN-03.3: Un médico solo puede pertenecer a un departamento a la vez

        Args:
            departamento: Departamento al que pertenece el médico
        """
        self.departamento = departamento

    def add_cita(self, cita: 'Cita') -> None:
        """
        Agrega una cita a la agenda del médico.

        Args:
            cita: Cita médica a agregar
        """
        if cita and cita not in self.citas:
            self.citas.append(cita)

    def get_citas(self) -> List['Cita']:
        """Retorna una copia de la lista de citas (inmutable)."""
        return self.citas.copy()

    def __str__(self) -> str:
        return (
            f"Medico{{nombre='{self.nombre}', apellido='{self.apellido}', "
            f"dni='{self.dni}', matricula='{self.matricula}', "
            f"especialidad={self.especialidad.get_descripcion()}}}"
        )

    def __repr__(self) -> str:
        return (
            f"Medico(nombre='{self.nombre}', apellido='{self.apellido}', "
            f"dni='{self.dni}', matricula={self.matricula}, "
            f"especialidad={self.especialidad.name})"
        )

    def __hash__(self) -> int:
        """Hash basado en DNI para uso en diccionarios."""
        return hash(self.dni)

    def __eq__(self, other) -> bool:
        """Igualdad basada en DNI."""
        if not isinstance(other, Medico):
            return False
        return self.dni == other.dni