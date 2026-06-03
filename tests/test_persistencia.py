"""Tests de persistencia CSV (guardar / cargar) de CitaManager."""

from datetime import date, timedelta
from decimal import Decimal

from python_hospital.entidades import (
    EstadoCita, Paciente, Medico, Sala, Matricula, TipoSangre, EspecialidadMedica,
)
from python_hospital.servicio import CitaManager


def test_round_trip_csv(tmp_path, manager, hospital, paciente, cardiologo, sala_cardio, fecha_futura):
    # Programar dos citas; una con observaciones que contienen una coma.
    c1 = manager.programar_cita(paciente, cardiologo, sala_cardio, fecha_futura, Decimal("150000.00"))
    c1.set_observaciones("Control de rutina, con seguimiento")
    c1.set_estado(EstadoCita.COMPLETADA)
    manager.programar_cita(paciente, cardiologo, sala_cardio, fecha_futura + timedelta(hours=3), Decimal("80000.00"))

    archivo = tmp_path / "citas.csv"
    manager.guardar_citas(str(archivo))
    assert archivo.exists()

    # Cargar en un gestor nuevo con los mapas de resolución de entidades.
    nuevo = CitaManager()
    nuevo.cargar_citas(
        str(archivo),
        pacientes={paciente.dni: paciente},
        medicos={cardiologo.dni: cardiologo},
        salas={sala_cardio.numero: sala_cardio},
    )

    assert len(nuevo.citas) == 2
    cargada = nuevo.get_citas_por_paciente(paciente)[0]
    assert cargada.paciente.dni == paciente.dni
    assert cargada.medico.dni == cardiologo.dni
    assert cargada.sala.numero == sala_cardio.numero
    assert cargada.costo == Decimal("150000.00")
    assert cargada.estado == EstadoCita.COMPLETADA
    # La coma de las observaciones debe restaurarse tras el round-trip.
    assert cargada.observaciones == "Control de rutina, con seguimiento"


def test_cargar_limpia_estado_previo(tmp_path, manager, paciente, cardiologo, sala_cardio, fecha_futura):
    manager.programar_cita(paciente, cardiologo, sala_cardio, fecha_futura, Decimal("150000.00"))
    archivo = tmp_path / "citas.csv"
    manager.guardar_citas(str(archivo))

    # cargar_citas() debe vaciar lo anterior antes de cargar (no duplicar).
    manager.cargar_citas(
        str(archivo),
        pacientes={paciente.dni: paciente},
        medicos={cardiologo.dni: cardiologo},
        salas={sala_cardio.numero: sala_cardio},
    )
    assert len(manager.citas) == 1


def test_cargar_actualiza_relaciones_bidireccionales(tmp_path, manager, paciente, cardiologo, sala_cardio, fecha_futura):
    """Tras cargar un CSV, las entidades referenciadas reflejan la cita en su propia lista."""
    manager.programar_cita(paciente, cardiologo, sala_cardio, fecha_futura, Decimal("150000.00"))
    archivo = tmp_path / "citas.csv"
    manager.guardar_citas(str(archivo))

    # Entidades FRESCAS, con los mismos identificadores y citas vacías al inicio.
    p2 = Paciente(nombre="María", apellido="López", dni=paciente.dni, fecha_nacimiento=date(1985, 1, 1),
                  tipo_sangre=TipoSangre.A_POSITIVO, telefono="1", direccion="1")
    m2 = Medico(nombre="Carlos", apellido="González", dni=cardiologo.dni, fecha_nacimiento=date(1975, 1, 1),
                tipo_sangre=TipoSangre.O_POSITIVO, matricula=Matricula(numero="MP-12345"),
                especialidad=EspecialidadMedica.CARDIOLOGIA)
    s2 = Sala(numero=sala_cardio.numero, tipo="Consultorio")
    assert p2.get_citas() == [] and m2.get_citas() == [] and s2.get_citas() == []

    nuevo = CitaManager()
    nuevo.cargar_citas(str(archivo), {p2.dni: p2}, {m2.dni: m2}, {s2.numero: s2})

    # La relación bidireccional quedó reconstruida (simetría con programar_cita).
    assert len(p2.get_citas()) == 1
    assert len(m2.get_citas()) == 1
    assert len(s2.get_citas()) == 1
