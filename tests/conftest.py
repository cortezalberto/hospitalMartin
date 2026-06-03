"""Fixtures compartidas para la suite de tests del Sistema de Gestión Hospitalaria."""

from datetime import date, datetime, timedelta
from decimal import Decimal

import pytest

from python_hospital.entidades import (
    Hospital, Departamento, Sala, Medico, Paciente,
    Matricula, TipoSangre, EspecialidadMedica,
)
from python_hospital.servicio import CitaManager


@pytest.fixture
def hospital() -> Hospital:
    """Hospital con un departamento de Cardiología y otro de Pediatría."""
    h = Hospital(nombre="Hospital Central", direccion="Av. Siempre Viva 123", telefono="011-4000-0000")
    cardio = Departamento(nombre="Cardiología", especialidad=EspecialidadMedica.CARDIOLOGIA)
    pedia = Departamento(nombre="Pediatría", especialidad=EspecialidadMedica.PEDIATRIA)
    h.agregar_departamento(cardio)
    h.agregar_departamento(pedia)
    cardio.crear_sala("CARD-101", "Consultorio")
    pedia.crear_sala("PED-201", "Consultorio")
    return h


@pytest.fixture
def cardiologo(hospital: Hospital) -> Medico:
    """Médico cardiólogo ya asignado a su departamento."""
    medico = Medico(
        nombre="Carlos", apellido="González", dni="12345678",
        fecha_nacimiento=date(1975, 5, 15), tipo_sangre=TipoSangre.O_POSITIVO,
        matricula=Matricula(numero="MP-12345"), especialidad=EspecialidadMedica.CARDIOLOGIA,
    )
    depto_cardio = next(d for d in hospital.get_departamentos() if d.especialidad == EspecialidadMedica.CARDIOLOGIA)
    depto_cardio.agregar_medico(medico)
    return medico


@pytest.fixture
def paciente(hospital: Hospital) -> Paciente:
    """Paciente registrado en el hospital."""
    p = Paciente(
        nombre="María", apellido="López", dni="11111111",
        fecha_nacimiento=date(1985, 12, 5), tipo_sangre=TipoSangre.A_POSITIVO,
        telefono="011-1111-1111", direccion="Calle Falsa 123",
    )
    hospital.agregar_paciente(p)
    return p


@pytest.fixture
def sala_cardio(hospital: Hospital) -> Sala:
    """Sala del departamento de Cardiología."""
    depto = next(d for d in hospital.get_departamentos() if d.especialidad == EspecialidadMedica.CARDIOLOGIA)
    return depto.get_salas()[0]


@pytest.fixture
def sala_pediatria(hospital: Hospital) -> Sala:
    """Sala del departamento de Pediatría."""
    depto = next(d for d in hospital.get_departamentos() if d.especialidad == EspecialidadMedica.PEDIATRIA)
    return depto.get_salas()[0]


@pytest.fixture
def manager() -> CitaManager:
    """Gestor de citas vacío."""
    return CitaManager()


@pytest.fixture
def fecha_futura() -> datetime:
    """Una fecha/hora válida en el futuro."""
    return datetime.now() + timedelta(days=1, hours=2)
