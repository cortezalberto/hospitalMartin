"""Tests de las reglas de negocio recién implementadas: inmutabilidad, unicidad,
relaciones exclusivas, None-checks y el parámetro observaciones."""

from datetime import date
from decimal import Decimal

import pytest
from pydantic import ValidationError

from python_hospital.entidades import (
    Hospital, Departamento, Sala, Medico, Paciente,
    Matricula, TipoSangre, EspecialidadMedica,
)


# ----- Inmutabilidad real (Field frozen) -----

def test_dni_inmutable(paciente):
    with pytest.raises(ValidationError):
        paciente.dni = "99999999"


def test_numero_sala_inmutable(sala_cardio):
    with pytest.raises(ValidationError):
        sala_cardio.numero = "OTRA-1"


def test_especialidad_departamento_inmutable(hospital):
    depto = hospital.get_departamentos()[0]
    with pytest.raises(ValidationError):
        depto.especialidad = EspecialidadMedica.PEDIATRIA


def test_numero_historia_inmutable(paciente):
    with pytest.raises(ValidationError):
        paciente.get_historia_clinica().numero_historia = "HC-X"


def test_matricula_inmutable():
    m = Matricula(numero="MP-12345")
    with pytest.raises(ValidationError):
        m.numero = "MP-99999"


def test_campos_no_identidad_siguen_mutables(sala_cardio):
    sala_cardio.tipo = "Quirófano"   # tipo NO es identidad → mutable
    assert sala_cardio.tipo == "Quirófano"


# ----- Unicidad de DNI (RN-03.1 / RN-04.1) -----

def test_paciente_dni_duplicado_rechazado(hospital, paciente):
    duplicado = Paciente(
        nombre="Otra", apellido="Persona", dni=paciente.dni,  # mismo DNI
        fecha_nacimiento=date(1990, 1, 1), tipo_sangre=TipoSangre.B_POSITIVO,
        telefono="1", direccion="1",
    )
    with pytest.raises(ValueError, match="DNI"):
        hospital.agregar_paciente(duplicado)


def test_medico_dni_duplicado_rechazado(hospital, cardiologo):
    depto_cardio = next(d for d in hospital.get_departamentos() if d.especialidad == EspecialidadMedica.CARDIOLOGIA)
    duplicado = Medico(
        nombre="Otro", apellido="Doc", dni=cardiologo.dni,  # mismo DNI
        fecha_nacimiento=date(1970, 1, 1), tipo_sangre=TipoSangre.B_POSITIVO,
        matricula=Matricula(numero="MP-99999"), especialidad=EspecialidadMedica.CARDIOLOGIA,
    )
    with pytest.raises(ValueError, match="DNI"):
        depto_cardio.agregar_medico(duplicado)


def test_agregar_mismo_paciente_es_idempotente(hospital, paciente):
    n = len(hospital.get_pacientes())
    hospital.agregar_paciente(paciente)   # mismo objeto otra vez: no duplica, no rompe
    assert len(hospital.get_pacientes()) == n


# ----- Nombre de departamento único (RN-02.4) -----

def test_nombre_departamento_duplicado_rechazado(hospital):
    repetido = Departamento(nombre="Cardiología", especialidad=EspecialidadMedica.NEUROLOGIA)
    with pytest.raises(ValueError, match="nombre"):
        hospital.agregar_departamento(repetido)


# ----- Relaciones exclusivas (RN-04.3 / RN-03.4) -----

def test_paciente_en_un_solo_hospital(hospital, paciente):
    otro = Hospital(nombre="Otro Hospital", direccion="X", telefono="1")
    with pytest.raises(ValueError, match="otro hospital"):
        otro.agregar_paciente(paciente)


def test_medico_en_un_solo_departamento(hospital, cardiologo):
    # Departamento de cardiología independiente (no agregado a un hospital).
    otro_depto = Departamento(nombre="Cardiología 2", especialidad=EspecialidadMedica.CARDIOLOGIA)
    with pytest.raises(ValueError, match="otro departamento"):
        otro_depto.agregar_medico(cardiologo)


# ----- None-checks en programar_cita (RN-07.5) -----

@pytest.mark.parametrize("kwargs", [
    {"paciente": None},
    {"medico": None},
    {"sala": None},
])
def test_programar_cita_rechaza_none(manager, paciente, cardiologo, sala_cardio, fecha_futura, kwargs):
    args = dict(paciente=paciente, medico=cardiologo, sala=sala_cardio,
                fecha_hora=fecha_futura, costo=Decimal("150000"))
    args.update(kwargs)
    with pytest.raises(ValueError):
        manager.programar_cita(**args)


# ----- Invariantes operativos (RN-01.4 / RN-02.3) -----

def test_departamento_operativo_requiere_sala():
    depto = Departamento(nombre="Vacío", especialidad=EspecialidadMedica.UROLOGIA)
    assert depto.esta_operativo() is False
    depto.crear_sala("URO-1", "Consultorio")
    assert depto.esta_operativo() is True


def test_hospital_operativo_requiere_departamento_con_sala():
    h = Hospital(nombre="H", direccion="X", telefono="1")
    assert h.esta_operativo() is False
    depto = Departamento(nombre="Cardio", especialidad=EspecialidadMedica.CARDIOLOGIA)
    h.agregar_departamento(depto)
    assert h.esta_operativo() is False        # depto sin salas
    depto.crear_sala("CARD-1", "Consultorio")
    assert h.esta_operativo() is True


# ----- observaciones como parámetro (CA-07.4) -----

def test_programar_cita_acepta_observaciones(manager, paciente, cardiologo, sala_cardio, fecha_futura):
    cita = manager.programar_cita(
        paciente, cardiologo, sala_cardio, fecha_futura, Decimal("150000"),
        observaciones="Paciente con antecedentes",
    )
    assert cita.observaciones == "Paciente con antecedentes"
