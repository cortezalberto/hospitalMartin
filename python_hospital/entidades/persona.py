"""
Clase abstracta base Persona.

[HU-03] Registro de médicos
[HU-04] Registro de pacientes
Template Method Pattern: Proporciona estructura común para Medico y Paciente
"""

import re
from abc import ABC
from datetime import date
from pydantic import BaseModel, ConfigDict, Field, field_validator

from .tipo_sangre import TipoSangre


class Persona(BaseModel, ABC):
    """
    Clase abstracta base para entidades que representan personas en el sistema.

    Proporciona atributos y validaciones comunes para Medico y Paciente.

    Attributes:
        nombre: Nombre de la persona
        apellido: Apellido de la persona
        dni: Documento Nacional de Identidad (7-8 dígitos)
        fecha_nacimiento: Fecha de nacimiento
        tipo_sangre: Tipo sanguíneo
    """

    model_config = ConfigDict(arbitrary_types_allowed=True, validate_assignment=True)

    nombre: str = Field(..., min_length=1)
    apellido: str = Field(..., min_length=1)
    dni: str = Field(..., min_length=7, max_length=8, pattern=r'^\d{7,8}$', frozen=True)
    fecha_nacimiento: date
    tipo_sangre: TipoSangre

    def __init__(self, **data):
        # Persona es ABSTRACTA: sólo se instancian sus subclases (Medico, Paciente).
        # `ABC` por sí solo no lo impide al no haber @abstractmethod, así que se valida aquí.
        if type(self) is Persona:
            raise TypeError(
                "Persona es una clase abstracta y no puede instanciarse directamente; "
                "usá Medico o Paciente."
            )
        super().__init__(**data)

    @field_validator('nombre', 'apellido')
    @classmethod
    def validar_string(cls, v: str) -> str:
        """Valida y limpia strings (trim)."""
        if not v or not v.strip():
            raise ValueError("El campo no puede ser nulo ni vacío")
        return v.strip()

    @field_validator('dni')
    @classmethod
    def validar_dni(cls, v: str) -> str:
        """Valida el formato del DNI (7-8 dígitos)."""
        if not v:
            raise ValueError("El DNI no puede ser nulo")
        if not re.match(r'^\d{7,8}$', v):
            raise ValueError(f"El DNI '{v}' debe tener 7 u 8 dígitos")
        return v

    @property
    def nombre_completo(self) -> str:
        """Retorna el nombre completo (nombre + apellido)."""
        return f"{self.nombre} {self.apellido}"

    @property
    def edad(self) -> int:
        """Calcula y retorna la edad actual de la persona."""
        hoy = date.today()
        return hoy.year - self.fecha_nacimiento.year - (
            (hoy.month, hoy.day) < (self.fecha_nacimiento.month, self.fecha_nacimiento.day)
        )

    def __str__(self) -> str:
        return (
            f"Persona{{nombre='{self.nombre}', apellido='{self.apellido}', "
            f"dni='{self.dni}', fechaNacimiento={self.fecha_nacimiento}, "
            f"tipoSangre={self.tipo_sangre.get_descripcion()}}}"
        )