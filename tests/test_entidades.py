"""Tests de validación y comportamiento de las entidades del dominio."""

from datetime import date, datetime

import pytest
from pydantic import ValidationError

from python_hospital.entidades import (
    Hospital, Departamento, Medico, Paciente, Matricula,
    HistoriaClinica, Persona, TipoSangre, EspecialidadMedica,
)


# ----- Matricula -----

def test_matricula_valida():
    m = Matricula(numero="MP-12345")
    assert m.numero == "MP-12345"


@pytest.mark.parametrize("invalido", ["M-123", "MP-12", "12345", "MP-1234567", ""])
def test_matricula_formato_invalido(invalido):
    with pytest.raises(ValidationError):
        Matricula(numero=invalido)


def test_matricula_es_inmutable():
    m = Matricula(numero="MP-12345")
    with pytest.raises(ValidationError):
        m.numero = "MP-99999"


def test_matricula_igualdad_y_hash():
    a = Matricula(numero="MP-12345")
    b = Matricula(numero="MP-12345")
    assert a == b
    assert hash(a) == hash(b)


# ----- DNI / Persona (vía Paciente) -----

@pytest.mark.parametrize("dni", ["123", "123456789", "abcdefgh", "1234a678"])
def test_dni_invalido(dni):
    with pytest.raises(ValidationError):
        Paciente(
            nombre="X", apellido="Y", dni=dni, fecha_nacimiento=date(1990, 1, 1),
            tipo_sangre=TipoSangre.A_POSITIVO, telefono="1", direccion="1",
        )


@pytest.mark.parametrize("dni", ["1234567", "12345678"])
def test_dni_valido(dni):
    p = Paciente(
        nombre="X", apellido="Y", dni=dni, fecha_nacimiento=date(1990, 1, 1),
        tipo_sangre=TipoSangre.A_POSITIVO, telefono="1", direccion="1",
    )
    assert p.dni == dni


def test_persona_es_abstracta():
    # Persona no puede instanciarse directamente; sólo Medico/Paciente.
    with pytest.raises(TypeError):
        Persona(
            nombre="X", apellido="Y", dni="12345678", fecha_nacimiento=date(1990, 1, 1),
            tipo_sangre=TipoSangre.A_POSITIVO,
        )


def test_nombre_completo_y_edad():
    p = Paciente(
        nombre="  Ana ", apellido="Pérez", dni="22222222", fecha_nacimiento=date(2000, 1, 1),
        tipo_sangre=TipoSangre.O_NEGATIVO, telefono="1", direccion="1",
    )
    assert p.nombre_completo == "Ana Pérez"   # se aplica strip()
    assert p.edad >= 25


# ----- HistoriaClinica auto-generada -----

def test_historia_clinica_autogenerada():
    p = Paciente(
        nombre="Ana", apellido="Pérez", dni="22222222", fecha_nacimiento=date(2000, 1, 1),
        tipo_sangre=TipoSangre.O_NEGATIVO, telefono="1", direccion="1",
    )
    hc = p.get_historia_clinica()
    assert isinstance(hc, HistoriaClinica)
    assert hc.numero_historia == f"HC-22222222-{datetime.now().year}"


def test_historia_clinica_solo_agrega():
    p = Paciente(
        nombre="Ana", apellido="Pérez", dni="22222222", fecha_nacimiento=date(2000, 1, 1),
        tipo_sangre=TipoSangre.O_NEGATIVO, telefono="1", direccion="1",
    )
    hc = p.get_historia_clinica()
    hc.agregar_diagnostico("Hipertensión")
    hc.agregar_alergia("Penicilina")
    assert hc.get_diagnosticos() == ["Hipertensión"]
    assert hc.get_alergias() == ["Penicilina"]
    with pytest.raises(ValueError):
        hc.agregar_diagnostico("   ")


# ----- Departamento: regla de especialidad -----

def test_agregar_medico_especialidad_incompatible(hospital: Hospital):
    pediatra = Medico(
        nombre="Ana", apellido="Martínez", dni="23456789", fecha_nacimiento=date(1980, 8, 22),
        tipo_sangre=TipoSangre.O_NEGATIVO, matricula=Matricula(numero="MP-23456"),
        especialidad=EspecialidadMedica.PEDIATRIA,
    )
    depto_cardio = next(d for d in hospital.get_departamentos() if d.especialidad == EspecialidadMedica.CARDIOLOGIA)
    with pytest.raises(ValueError):
        depto_cardio.agregar_medico(pediatra)


def test_crear_sala_duplicada(hospital: Hospital):
    depto = hospital.get_departamentos()[0]
    with pytest.raises(ValueError):
        depto.crear_sala(depto.get_salas()[0].numero, "Otro")


# ----- Copias defensivas -----

def test_getters_devuelven_copias(hospital: Hospital):
    deptos = hospital.get_departamentos()
    n = len(deptos)
    deptos.append("basura")            # mutar la copia
    assert len(hospital.get_departamentos()) == n   # no afecta al original


# ----- Relación bidireccional -----

def test_relacion_bidireccional_hospital_paciente(hospital: Hospital, paciente: Paciente):
    assert paciente in hospital.get_pacientes()
    assert paciente.hospital is hospital
