"""
Interface del servicio de gestión de citas (Protocol).

[HU-07] Programación de citas
[HU-10] Consulta de citas
[HU-11] Persistencia de datos

Service Pattern: Define el contrato para operaciones de gestión de citas.
"""

from abc import ABC, abstractmethod
from datetime import datetime
from decimal import Decimal
from typing import List, Dict, Protocol

from ..entidades import Paciente, Medico, Sala, Cita
from .cita_exception import CitaException


class CitaService(Protocol):
    """
    Interface que define las operaciones de gestión de citas médicas.

    Este protocolo establece el contrato que debe cumplir cualquier
    implementación del servicio de citas.
    """

    def programar_cita(
        self,
        paciente: Paciente,
        medico: Medico,
        sala: Sala,
        fecha_hora: datetime,
        costo: Decimal,
        observaciones: str = ""
    ) -> Cita:
        """
        Programa una nueva cita médica con validaciones de negocio.

        [HU-07] Programación de citas
        [HU-08] Validación de disponibilidad
        [HU-09] Validación de especialidades

        Args:
            paciente: Paciente de la cita
            medico: Médico asignado
            sala: Sala donde se realizará
            fecha_hora: Fecha y hora programada
            costo: Costo de la consulta

        Returns:
            La cita creada

        Raises:
            CitaException: Si hay errores de validación
        """
        ...

    def get_citas_por_paciente(self, paciente: Paciente) -> List[Cita]:
        """
        Obtiene todas las citas de un paciente.

        [HU-10] Consulta de citas

        Args:
            paciente: Paciente a consultar

        Returns:
            Lista inmutable de citas del paciente
        """
        ...

    def get_citas_por_medico(self, medico: Medico) -> List[Cita]:
        """
        Obtiene todas las citas de un médico.

        Args:
            medico: Médico a consultar

        Returns:
            Lista inmutable de citas del médico
        """
        ...

    def get_citas_por_sala(self, sala: Sala) -> List[Cita]:
        """
        Obtiene todas las citas de una sala.

        Args:
            sala: Sala a consultar

        Returns:
            Lista inmutable de citas de la sala
        """
        ...

    def guardar_citas(self, filename: str) -> None:
        """
        Guarda todas las citas en un archivo CSV.

        [HU-11] Persistencia de datos

        Args:
            filename: Nombre del archivo CSV

        Raises:
            IOError: Si ocurre un error de escritura
        """
        ...

    def cargar_citas(
        self,
        filename: str,
        pacientes: Dict[str, Paciente],
        medicos: Dict[str, Medico],
        salas: Dict[str, Sala]
    ) -> None:
        """
        Carga citas desde un archivo CSV.

        Args:
            filename: Nombre del archivo CSV
            pacientes: Mapa de pacientes por DNI
            medicos: Mapa de médicos por DNI
            salas: Mapa de salas por número

        Raises:
            IOError: Si ocurre un error de lectura
            CitaException: Si hay errores en el formato o referencias
        """
        ...