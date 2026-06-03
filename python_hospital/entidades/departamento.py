"""
Clase Departamento para organizar el hospital por especialidades.

[HU-02] Gestión de departamentos
RN-02.1: La especialidad del departamento es inmutable
RN-02.2: Solo se pueden asignar médicos con especialidad compatible
RN-02.3: Un departamento debe tener al menos una sala
"""

from typing import List, Optional, TYPE_CHECKING, Any
from pydantic import BaseModel, ConfigDict, Field, field_validator

from .especialidad_medica import EspecialidadMedica
from .sala import Sala

if TYPE_CHECKING:
    from .hospital import Hospital
    from .medico import Medico


class Departamento(BaseModel):
    """
    Representa un departamento del hospital organizado por especialidad médica.

    Attributes:
        nombre: Nombre del departamento
        especialidad: Especialidad médica del departamento (inmutable)
        hospital: Hospital al que pertenece
        medicos: Lista de médicos asignados al departamento
        salas: Lista de salas del departamento
    """

    model_config = ConfigDict(arbitrary_types_allowed=True, validate_assignment=True)

    nombre: str = Field(..., min_length=1)
    especialidad: EspecialidadMedica = Field(..., frozen=True)   # RN-02.1: inmutable
    hospital: Optional[Any] = Field(default=None, exclude=True)  # Hospital
    medicos: List[Any] = Field(default_factory=list, exclude=True)  # List[Medico]
    salas: List[Sala] = Field(default_factory=list, exclude=True)

    @field_validator('nombre')
    @classmethod
    def validar_nombre(cls, v: str) -> str:
        """Valida y limpia el nombre del departamento."""
        if not v or not v.strip():
            raise ValueError("El nombre del departamento no puede ser nulo ni vacío")
        return v.strip()

    def set_hospital(self, hospital: 'Hospital') -> None:
        """
        Establece el hospital del departamento (relación bidireccional).

        Args:
            hospital: Hospital al que pertenece el departamento
        """
        self.hospital = hospital

    def agregar_medico(self, medico: 'Medico') -> None:
        """
        Agrega un médico al departamento con validación de especialidad.

        [HU-02] RN-02.2: Solo se pueden asignar médicos con especialidad compatible

        Args:
            medico: Médico a agregar al departamento

        Raises:
            ValueError: Si el médico es nulo o si su especialidad no coincide
        """
        if not medico:
            raise ValueError("El médico no puede ser nulo")

        # [HU-02] RN-02.2: Validar que la especialidad coincida
        if medico.especialidad != self.especialidad:
            raise ValueError(
                f"La especialidad del médico ({medico.especialidad.get_descripcion()}) "
                f"no coincide con la del departamento ({self.especialidad.get_descripcion()})"
            )

        # [HU-03] RN-03.1: el DNI del médico debe ser único en el sistema.
        # Si el departamento ya pertenece a un hospital, se valida en todo el hospital;
        # si todavía no, al menos dentro de este departamento.
        if self.hospital is not None:
            medicos_existentes = [m for d in self.hospital.get_departamentos() for m in d.get_medicos()]
        else:
            medicos_existentes = list(self.medicos)
        existente = next((m for m in medicos_existentes if m.dni == medico.dni), None)
        if existente is not None and existente is not medico:
            raise ValueError(f"Ya existe un médico registrado con DNI '{medico.dni}'")

        # [HU-03] RN-03.4: un médico solo puede pertenecer a un departamento a la vez
        if medico.departamento is not None and medico.departamento is not self:
            raise ValueError("El médico ya pertenece a otro departamento")

        if medico not in self.medicos:
            self.medicos.append(medico)
            medico.set_departamento(self)

    def crear_sala(self, numero: str, tipo: str) -> Sala:
        """
        Crea y agrega una nueva sala al departamento.

        Args:
            numero: Número identificador de la sala
            tipo: Tipo de sala (consulta, cirugía, etc.)

        Returns:
            La sala creada

        Raises:
            ValueError: Si ya existe una sala con ese número
        """
        # Verificar que no exista una sala con el mismo número
        for sala in self.salas:
            if sala.numero == numero:
                raise ValueError(f"Ya existe una sala con el número '{numero}' en este departamento")

        sala = Sala(numero=numero, tipo=tipo)
        self.agregar_sala(sala)
        return sala

    def agregar_sala(self, sala: Sala) -> None:
        """
        Agrega una sala existente al departamento.

        Args:
            sala: Sala a agregar

        Raises:
            ValueError: Si la sala es nula
        """
        if not sala:
            raise ValueError("La sala no puede ser nula")

        if sala not in self.salas:
            self.salas.append(sala)
            sala.set_departamento(self)

    def get_medicos(self) -> List['Medico']:
        """Retorna una copia de la lista de médicos (inmutable)."""
        return self.medicos.copy()

    def get_salas(self) -> List[Sala]:
        """Retorna una copia de la lista de salas (inmutable)."""
        return self.salas.copy()

    def esta_operativo(self) -> bool:
        """
        [HU-02] RN-02.3: un departamento necesita al menos una sala para funcionar.

        Returns:
            True si el departamento tiene al menos una sala.
        """
        return len(self.salas) > 0

    def __str__(self) -> str:
        return (
            f"Departamento{{nombre='{self.nombre}', "
            f"especialidad={self.especialidad.get_descripcion()}, "
            f"medicos={len(self.medicos)}, salas={len(self.salas)}}}"
        )

    def __repr__(self) -> str:
        return (
            f"Departamento(nombre='{self.nombre}', "
            f"especialidad={self.especialidad.name})"
        )