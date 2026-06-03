"""
Clase Cita para representar citas médicas.

[HU-07] Programación de citas
[HU-11] Persistencia de datos
RN-07.1: No se pueden programar citas en el pasado
RN-07.2: El costo debe ser un valor positivo
RN-07.3: Los datos de paciente, médico y sala son inmutables
RN-07.4: El estado inicial es siempre PROGRAMADA
"""

from datetime import datetime
from decimal import Decimal
from typing import Dict
from pydantic import BaseModel, ConfigDict, Field

from .paciente import Paciente
from .medico import Medico
from .sala import Sala
from .estado_cita import EstadoCita


class Cita(BaseModel):
    """
    Representa una cita médica programada.

    Vincula un paciente con un médico en una sala específica
    en una fecha y hora determinada.

    Attributes:
        paciente: Paciente de la cita (inmutable)
        medico: Médico asignado (inmutable)
        sala: Sala donde se realizará (inmutable)
        fecha_hora: Fecha y hora programada (inmutable)
        costo: Costo de la consulta (inmutable)
        estado: Estado actual de la cita (mutable)
        observaciones: Notas adicionales (mutable)
    """

    model_config = ConfigDict(arbitrary_types_allowed=True, validate_assignment=True)

    # Núcleo de la cita: inmutable por convención (no se exponen setters).
    # Sólo estado y observaciones son mutables (ver set_estado/set_observaciones).
    paciente: Paciente
    medico: Medico
    sala: Sala
    fecha_hora: datetime
    costo: Decimal = Field(..., gt=0)
    estado: EstadoCita = EstadoCita.PROGRAMADA
    observaciones: str = ""

    def set_estado(self, estado: EstadoCita) -> None:
        """
        Cambia el estado de la cita.

        [HU-12] Gestión de estados de cita

        Args:
            estado: Nuevo estado de la cita

        Raises:
            ValueError: Si el estado es nulo
        """
        if not isinstance(estado, EstadoCita):
            raise ValueError("El estado debe ser una instancia de EstadoCita")

        # Asignación directa: con validate_assignment=True Pydantic revalida el tipo.
        self.estado = estado

    def set_observaciones(self, observaciones: str) -> None:
        """
        Establece las observaciones de la cita.

        Args:
            observaciones: Texto de observaciones
        """
        self.observaciones = observaciones if observaciones else ""

    def to_csv_string(self) -> str:
        """
        Serializa la cita a formato CSV.

        [HU-11] Persistencia de datos
        Formato: DNI_Paciente,DNI_Medico,Numero_Sala,FechaHora,Costo,Estado,Observaciones

        Returns:
            String en formato CSV

        Note:
            Las comas en observaciones se reemplazan por punto y coma
        """
        observaciones_escapadas = self.observaciones.replace(',', ';')

        return (
            f"{self.paciente.dni},"
            f"{self.medico.dni},"
            f"{self.sala.numero},"
            f"{self.fecha_hora.isoformat()},"
            f"{str(self.costo)},"
            f"{self.estado.name},"
            f"{observaciones_escapadas}"
        )

    @classmethod
    def from_csv_string(
        cls,
        csv_string: str,
        pacientes: Dict[str, Paciente],
        medicos: Dict[str, Medico],
        salas: Dict[str, Sala]
    ) -> 'Cita':
        """
        Deserializa una cita desde formato CSV.

        [HU-11] Persistencia de datos

        Args:
            csv_string: String en formato CSV
            pacientes: Mapa de pacientes por DNI
            medicos: Mapa de médicos por DNI
            salas: Mapa de salas por número

        Returns:
            Instancia de Cita deserializada

        Raises:
            ValueError: Si el formato CSV es inválido o falta alguna entidad
        """
        valores = csv_string.split(',')

        if len(valores) != 7:
            raise ValueError(f"Formato de CSV inválido para Cita: {csv_string}")

        dni_paciente = valores[0]
        dni_medico = valores[1]
        numero_sala = valores[2]
        fecha_hora_str = valores[3]
        costo_str = valores[4]
        estado_str = valores[5]
        observaciones = valores[6].replace(';', ',')

        # Resolver referencias
        paciente = pacientes.get(dni_paciente)
        if not paciente:
            raise ValueError(f"Paciente no encontrado: {dni_paciente}")

        medico = medicos.get(dni_medico)
        if not medico:
            raise ValueError(f"Médico no encontrado: {dni_medico}")

        sala = salas.get(numero_sala)
        if not sala:
            raise ValueError(f"Sala no encontrada: {numero_sala}")

        # Parsear fecha, costo y estado
        fecha_hora = datetime.fromisoformat(fecha_hora_str)
        costo = Decimal(costo_str)
        estado = EstadoCita[estado_str]

        # Crear cita
        cita = cls(
            paciente=paciente,
            medico=medico,
            sala=sala,
            fecha_hora=fecha_hora,
            costo=costo,
            estado=estado,
            observaciones=observaciones
        )

        return cita

    def __str__(self) -> str:
        return (
            f"Cita{{paciente={self.paciente.nombre_completo}, "
            f"medico={self.medico.nombre_completo}, "
            f"sala={self.sala.numero}, "
            f"fechaHora={self.fecha_hora.strftime('%Y-%m-%d %H:%M')}, "
            f"estado={self.estado.get_descripcion()}, "
            f"costo={self.costo}}}"
        )

    def __repr__(self) -> str:
        return (
            f"Cita(paciente={self.paciente.dni}, medico={self.medico.dni}, "
            f"sala={self.sala.numero}, fecha_hora={self.fecha_hora})"
        )