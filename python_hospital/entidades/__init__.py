"""
Paquete de entidades del Sistema de Gestión Hospitalaria.

Este paquete contiene todas las clases del modelo de dominio:
- Enums: TipoSangre, EspecialidadMedica, EstadoCita
- Clases base: Persona, Matricula
- Entidades principales: Hospital, Departamento, Sala
- Personal: Medico, Paciente, HistoriaClinica
- Sistema de citas: Cita
"""

from .tipo_sangre import TipoSangre
from .especialidad_medica import EspecialidadMedica
from .estado_cita import EstadoCita
from .matricula import Matricula
from .persona import Persona
from .historia_clinica import HistoriaClinica
from .paciente import Paciente
from .medico import Medico
from .sala import Sala
from .departamento import Departamento
from .hospital import Hospital
from .cita import Cita

__all__ = [
    'TipoSangre',
    'EspecialidadMedica',
    'EstadoCita',
    'Matricula',
    'Persona',
    'HistoriaClinica',
    'Paciente',
    'Medico',
    'Sala',
    'Departamento',
    'Hospital',
    'Cita',
]