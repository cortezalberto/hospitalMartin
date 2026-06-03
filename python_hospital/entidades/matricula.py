"""
Clase Matricula para validación de matrículas profesionales médicas.

[HU-03] Registro de médicos
RN-03.1: La matrícula profesional es única e inmutable
RN-03.4: Validación de formato MP-NNNN(N)(N)
"""

import re
from pydantic import BaseModel, ConfigDict, Field, field_validator


class Matricula(BaseModel):
    """
    Representa una matrícula profesional médica.

    Formato: MP-NNNNNN donde N son dígitos (4 a 6 dígitos).
    Ejemplo: MP-12345, MP-123456

    Attributes:
        numero: Número de matrícula en formato MP-NNNNNN
    """

    model_config = ConfigDict(frozen=True)  # Value object inmutable

    numero: str = Field(..., min_length=1, description="Número de matrícula en formato MP-NNNNNN")

    @field_validator('numero')
    @classmethod
    def validar_formato(cls, v: str) -> str:
        """Valida el formato de la matrícula."""
        if not v or not v.strip():
            raise ValueError("El número de matrícula no puede ser nulo ni vacío")

        # Validar formato MP-NNNNNN (4 a 6 dígitos)
        patron = r'^MP-\d{4,6}$'
        if not re.match(patron, v):
            raise ValueError(
                f"La matrícula '{v}' no cumple con el formato MP-NNNNNN "
                "(4 a 6 dígitos). Ejemplo válido: MP-12345"
            )
        return v

    def __str__(self) -> str:
        return self.numero

    def __repr__(self) -> str:
        return f"Matricula(numero='{self.numero}')"

    def __hash__(self) -> int:
        return hash(self.numero)

    def __eq__(self, other) -> bool:
        if not isinstance(other, Matricula):
            return False
        return self.numero == other.numero