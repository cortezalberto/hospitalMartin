"""Tests de las reglas de negocio de CitaManager (las 5 validaciones de programar_cita)."""

from datetime import date, datetime, timedelta
from decimal import Decimal

import pytest

from python_hospital.entidades import Medico, Matricula, TipoSangre, EspecialidadMedica
from python_hospital.servicio import CitaManager, CitaException


def _otro_cardiologo(hospital):
    """Crea y registra un segundo cardiólogo (para aislar el conflicto de sala)."""
    medico = Medico(
        nombre="Laura", apellido="Díaz", dni="87654321", fecha_nacimiento=date(1982, 2, 2),
        tipo_sangre=TipoSangre.A_NEGATIVO, matricula=Matricula(numero="MP-54321"),
        especialidad=EspecialidadMedica.CARDIOLOGIA,
    )
    depto = next(d for d in hospital.get_departamentos() if d.especialidad == EspecialidadMedica.CARDIOLOGIA)
    depto.agregar_medico(medico)
    return medico


# ----- Camino feliz -----

def test_programar_cita_exitosa(manager, paciente, cardiologo, sala_cardio, fecha_futura):
    cita = manager.programar_cita(paciente, cardiologo, sala_cardio, fecha_futura, Decimal("150000"))
    assert cita is not None
    assert cita in manager.citas
    assert cita in manager.get_citas_por_paciente(paciente)
    assert cita in manager.get_citas_por_medico(cardiologo)
    assert cita in manager.get_citas_por_sala(sala_cardio)


# ----- RN-07.1: fecha futura -----

def test_rechaza_fecha_pasada(manager, paciente, cardiologo, sala_cardio):
    pasado = datetime.now() - timedelta(days=1)
    with pytest.raises(CitaException, match="pasado"):
        manager.programar_cita(paciente, cardiologo, sala_cardio, pasado, Decimal("150000"))


# ----- RN-07.2: costo positivo -----

@pytest.mark.parametrize("costo", [Decimal("0"), Decimal("-1")])
def test_rechaza_costo_no_positivo(manager, paciente, cardiologo, sala_cardio, fecha_futura, costo):
    with pytest.raises(CitaException, match="costo"):
        manager.programar_cita(paciente, cardiologo, sala_cardio, fecha_futura, costo)


# ----- RN-08.1: disponibilidad del médico (2 h) -----

def test_rechaza_medico_no_disponible(manager, hospital, paciente, cardiologo, sala_cardio, fecha_futura):
    # Segunda sala de cardiología para que el conflicto sea SOLO del médico, no de la sala.
    depto = next(d for d in hospital.get_departamentos() if d.especialidad == EspecialidadMedica.CARDIOLOGIA)
    otra_sala = depto.crear_sala("CARD-102", "Quirófano")
    manager.programar_cita(paciente, cardiologo, sala_cardio, fecha_futura, Decimal("150000"))
    with pytest.raises(CitaException, match="médico"):
        manager.programar_cita(paciente, cardiologo, otra_sala, fecha_futura + timedelta(hours=1), Decimal("150000"))


# ----- RN-08.2: disponibilidad de la sala (2 h) -----

def test_rechaza_sala_no_disponible(manager, hospital, paciente, cardiologo, sala_cardio, fecha_futura):
    otro = _otro_cardiologo(hospital)  # distinto médico => el conflicto es SOLO de la sala
    manager.programar_cita(paciente, cardiologo, sala_cardio, fecha_futura, Decimal("150000"))
    with pytest.raises(CitaException, match="sala"):
        manager.programar_cita(paciente, otro, sala_cardio, fecha_futura + timedelta(hours=1), Decimal("150000"))


def test_permite_citas_separadas_2h(manager, paciente, cardiologo, sala_cardio, fecha_futura):
    manager.programar_cita(paciente, cardiologo, sala_cardio, fecha_futura, Decimal("150000"))
    # Exactamente 2 h después: la ventana es "< 2h", por lo que 2h justas se permite.
    cita2 = manager.programar_cita(paciente, cardiologo, sala_cardio, fecha_futura + timedelta(hours=2), Decimal("150000"))
    assert cita2 in manager.citas
    assert len(manager.citas) == 2


# ----- RN-09.1: especialidad médico = departamento de la sala -----

def test_rechaza_especialidad_incompatible(manager, paciente, cardiologo, sala_pediatria, fecha_futura):
    with pytest.raises(CitaException, match="especialidad"):
        manager.programar_cita(paciente, cardiologo, sala_pediatria, fecha_futura, Decimal("150000"))


# ----- Consultas por entidad -----

def test_consultas_por_entidad_devuelven_copias(manager, paciente, cardiologo, sala_cardio, fecha_futura):
    manager.programar_cita(paciente, cardiologo, sala_cardio, fecha_futura, Decimal("150000"))
    citas = manager.get_citas_por_paciente(paciente)
    citas.clear()  # mutar la copia
    assert len(manager.get_citas_por_paciente(paciente)) == 1
