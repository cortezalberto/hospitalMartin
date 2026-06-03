"""
Clase Paciente que hereda de Persona.

[HU-04] Registro de pacientes
RN-04.1: Cada paciente tiene una única historia clínica
RN-04.2: La historia clínica se genera automáticamente
RN-04.3: El DNI no puede duplicarse
RN-04.4: Los datos de contacto son obligatorios
"""

from typing import List, Optional, TYPE_CHECKING, Any
from pydantic import Field, field_validator, model_validator

from .persona import Persona
from .historia_clinica import HistoriaClinica

if TYPE_CHECKING:
    from .hospital import Hospital
    from .cita import Cita


class Paciente(Persona):
    """
    Representa un paciente del hospital.

    Extiende la clase Persona con información específica de pacientes:
    historia clínica, datos de contacto y relaciones con el hospital.

    Attributes:
        nombre: Nombre del paciente
        apellido: Apellido del paciente
        dni: Documento Nacional de Identidad (7-8 dígitos)
        fecha_nacimiento: Fecha de nacimiento
        tipo_sangre: Tipo sanguíneo
        telefono: Teléfono de contacto
        direccion: Dirección de residencia
        historia_clinica: Historia clínica del paciente (auto-generada)
        hospital: Hospital al que pertenece
        citas: Lista de citas médicas programadas
    """

    telefono: str = Field(..., min_length=1)
    direccion: str = Field(..., min_length=1)
    historia_clinica: Optional[Any] = Field(default=None, exclude=True)  # HistoriaClinica
    hospital: Optional[Any] = Field(default=None, exclude=True)  # Hospital
    citas: List[Any] = Field(default_factory=list, exclude=True)  # List[Cita]

    @field_validator('telefono', 'direccion')
    @classmethod
    def validar_campos_contacto(cls, v: str) -> str:
        """Valida y limpia campos de contacto."""
        if not v or not v.strip():
            raise ValueError("El campo no puede ser nulo ni vacío")
        return v.strip()

    @model_validator(mode='after')
    def generar_historia_clinica(self):
        """Genera automáticamente la historia clínica si no existe."""
        # [HU-04] RN-04.2: Generar historia clínica automáticamente
        if self.historia_clinica is None:
            numero_historia = HistoriaClinica.generar_numero_historia(self.dni)
            self.historia_clinica = HistoriaClinica(
                numero_historia=numero_historia,
                paciente=self
            )
        return self

    def set_hospital(self, hospital: 'Hospital') -> None:
        """
        Establece el hospital del paciente (relación bidireccional).

        Args:
            hospital: Hospital al que pertenece el paciente
        """
        self.hospital = hospital

    def add_cita(self, cita: 'Cita') -> None:
        """
        Agrega una cita al historial del paciente.

        Args:
            cita: Cita médica a agregar
        """
        if cita and cita not in self.citas:
            self.citas.append(cita)

    def get_citas(self) -> List['Cita']:
        """Retorna una copia de la lista de citas (inmutable)."""
        return self.citas.copy()

    def get_historia_clinica(self) -> HistoriaClinica:
        """Retorna la historia clínica del paciente."""
        if self.historia_clinica is None:
            raise ValueError("El paciente no tiene historia clínica asignada")
        return self.historia_clinica

    def __str__(self) -> str:
        return (
            f"Paciente{{nombre='{self.nombre}', apellido='{self.apellido}', "
            f"dni='{self.dni}', telefono='{self.telefono}', "
            f"tipoSangre={self.tipo_sangre.get_descripcion()}}}"
        )

    def __repr__(self) -> str:
        return (
            f"Paciente(nombre='{self.nombre}', apellido='{self.apellido}', "
            f"dni='{self.dni}')"
        )

    def __hash__(self) -> int:
        """Hash basado en DNI para uso en diccionarios."""
        return hash(self.dni)

    def __eq__(self, other) -> bool:
        """Igualdad basada en DNI."""
        if not isinstance(other, Paciente):
            return False
        return self.dni == other.dni