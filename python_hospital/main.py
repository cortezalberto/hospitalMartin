"""
Sistema de Gestión Hospitalaria - Punto de entrada principal.

Este módulo demuestra todas las funcionalidades del sistema:
1. Inicialización de hospital y departamentos
2. Registro de médicos y pacientes
3. Programación de citas médicas
4. Consultas del sistema
5. Persistencia de datos (CSV)
6. Validaciones de reglas de negocio
7. Estadísticas del sistema
"""

from datetime import datetime, date, timedelta
from decimal import Decimal
from typing import List, Dict
from collections import defaultdict

from .entidades import (
    Hospital, Departamento, Sala, Medico, Paciente,
    TipoSangre, EspecialidadMedica, EstadoCita,
    Matricula, HistoriaClinica, Cita
)
from .servicio import CitaManager, CitaException


def main():
    """Función principal del sistema."""
    print("===== SISTEMA DE GESTIÓN HOSPITALARIA =====\n")

    try:
        # 1. Inicializar el hospital y su estructura
        hospital = inicializar_hospital()

        # 2. Crear y configurar médicos
        medicos = crear_medicos(hospital)

        # 3. Registrar pacientes
        pacientes = registrar_pacientes(hospital)

        # 4. Programar citas médicas
        cita_manager = CitaManager()
        programar_citas(cita_manager, medicos, pacientes, hospital)

        # 5. Mostrar información del sistema
        mostrar_informacion_completa(hospital, cita_manager)

        # 6. Probar persistencia de datos
        probar_persistencia(cita_manager, pacientes, medicos, hospital)

        # 7. Ejecutar pruebas de validación
        ejecutar_pruebas_validacion(cita_manager, medicos, pacientes, hospital)

        # 8. Mostrar estadísticas finales
        mostrar_estadisticas_finales(hospital)

        print("\n===== SISTEMA EJECUTADO EXITOSAMENTE =====")

    except Exception as e:
        print(f"\nError en el sistema: {e}")
        import traceback
        traceback.print_exc()


# ===== MÉTODOS DE INICIALIZACIÓN =====

def inicializar_hospital() -> Hospital:
    """Inicializa el hospital con departamentos y salas."""
    print("Inicializando hospital y departamentos...")

    # Crear hospital principal
    hospital = Hospital(
        nombre="Hospital Central",
        direccion="Av. Libertador 1234",
        telefono="011-4567-8901"
    )

    # Crear departamentos especializados
    cardiologia = Departamento(nombre="Cardiología", especialidad=EspecialidadMedica.CARDIOLOGIA)
    pediatria = Departamento(nombre="Pediatría", especialidad=EspecialidadMedica.PEDIATRIA)
    traumatologia = Departamento(nombre="Traumatología", especialidad=EspecialidadMedica.TRAUMATOLOGIA)

    # Asignar departamentos al hospital
    hospital.agregar_departamento(cardiologia)
    hospital.agregar_departamento(pediatria)
    hospital.agregar_departamento(traumatologia)

    # Crear salas por departamento
    crear_salas_por_departamento(cardiologia, pediatria, traumatologia)

    print(f"Hospital inicializado con {len(hospital.get_departamentos())} departamentos\n")
    return hospital


def crear_salas_por_departamento(cardiologia, pediatria, traumatologia):
    """Crea salas para cada departamento."""
    # Salas de Cardiología
    cardiologia.crear_sala("CARD-101", "Consultorio")
    cardiologia.crear_sala("CARD-102", "Quirófano")

    # Salas de Pediatría
    pediatria.crear_sala("PED-201", "Consultorio")

    # Salas de Traumatología
    traumatologia.crear_sala("TRAUMA-301", "Emergencias")


def crear_medicos(hospital: Hospital) -> List[Medico]:
    """Registra médicos especialistas en el hospital."""
    print("Registrando médicos especialistas...")

    medicos = []

    # Crear médicos especialistas
    cardiologo = Medico(
        nombre="Carlos",
        apellido="González",
        dni="12345678",
        fecha_nacimiento=date(1975, 5, 15),
        tipo_sangre=TipoSangre.A_POSITIVO,
        matricula=Matricula(numero="MP-12345"),
        especialidad=EspecialidadMedica.CARDIOLOGIA
    )

    pediatra = Medico(
        nombre="Ana",
        apellido="Martínez",
        dni="23456789",
        fecha_nacimiento=date(1980, 8, 22),
        tipo_sangre=TipoSangre.O_NEGATIVO,
        matricula=Matricula(numero="MP-23456"),
        especialidad=EspecialidadMedica.PEDIATRIA
    )

    traumatologo = Medico(
        nombre="Luis",
        apellido="Rodríguez",
        dni="34567890",
        fecha_nacimiento=date(1978, 3, 10),
        tipo_sangre=TipoSangre.B_POSITIVO,
        matricula=Matricula(numero="MP-34567"),
        especialidad=EspecialidadMedica.TRAUMATOLOGIA
    )

    # Asignar médicos a sus departamentos correspondientes
    for dep in hospital.get_departamentos():
        if dep.especialidad == EspecialidadMedica.CARDIOLOGIA:
            dep.agregar_medico(cardiologo)
            medicos.append(cardiologo)
        elif dep.especialidad == EspecialidadMedica.PEDIATRIA:
            dep.agregar_medico(pediatra)
            medicos.append(pediatra)
        elif dep.especialidad == EspecialidadMedica.TRAUMATOLOGIA:
            dep.agregar_medico(traumatologo)
            medicos.append(traumatologo)

    print(f"Registrados {len(medicos)} médicos especialistas\n")
    return medicos


def registrar_pacientes(hospital: Hospital) -> List[Paciente]:
    """Registra pacientes en el hospital."""
    print("Registrando pacientes...")

    pacientes = []

    # Crear pacientes con diferentes perfiles
    paciente_cardiaco = Paciente(
        nombre="María",
        apellido="López",
        dni="11111111",
        fecha_nacimiento=date(1985, 12, 5),
        tipo_sangre=TipoSangre.A_POSITIVO,
        telefono="011-1111-1111",
        direccion="Calle Falsa 123"
    )

    paciente_pediatrico = Paciente(
        nombre="Pedro",
        apellido="García",
        dni="22222222",
        fecha_nacimiento=date(2010, 6, 15),
        tipo_sangre=TipoSangre.O_POSITIVO,
        telefono="011-2222-2222",
        direccion="Av. Siempreviva 456"
    )

    paciente_traumatologico = Paciente(
        nombre="Elena",
        apellido="Fernández",
        dni="33333333",
        fecha_nacimiento=date(1992, 9, 28),
        tipo_sangre=TipoSangre.AB_NEGATIVO,
        telefono="011-3333-3333",
        direccion="Belgrano 789"
    )

    # Registrar pacientes en el hospital
    hospital.agregar_paciente(paciente_cardiaco)
    hospital.agregar_paciente(paciente_pediatrico)
    hospital.agregar_paciente(paciente_traumatologico)

    pacientes.extend([paciente_cardiaco, paciente_pediatrico, paciente_traumatologico])

    # Configurar historias clínicas
    configurar_historias_clinicas(paciente_cardiaco, paciente_pediatrico, paciente_traumatologico)

    print(f"Registrados {len(pacientes)} pacientes con historias clínicas\n")
    return pacientes


def configurar_historias_clinicas(paciente_cardiaco, paciente_pediatrico, paciente_traumatologico):
    """Agrega información a las historias clínicas de los pacientes."""
    # Historia clínica del paciente cardíaco
    paciente_cardiaco.get_historia_clinica().agregar_diagnostico("Hipertensión arterial")
    paciente_cardiaco.get_historia_clinica().agregar_tratamiento("Enalapril 10mg")
    paciente_cardiaco.get_historia_clinica().agregar_alergia("Penicilina")

    # Historia clínica del paciente pediátrico
    paciente_pediatrico.get_historia_clinica().agregar_diagnostico("Control pediátrico rutinario")
    paciente_pediatrico.get_historia_clinica().agregar_tratamiento("Vacunas al día")

    # Historia clínica del paciente traumatológico
    paciente_traumatologico.get_historia_clinica().agregar_diagnostico("Fractura de muñeca")
    paciente_traumatologico.get_historia_clinica().agregar_tratamiento("Inmovilización y fisioterapia")
    paciente_traumatologico.get_historia_clinica().agregar_alergia("Ibuprofeno")


# ===== GESTIÓN DE CITAS =====

def programar_citas(cita_manager: CitaManager, medicos: List[Medico], pacientes: List[Paciente], hospital: Hospital):
    """Programa citas médicas con diferentes especialidades."""
    print("Programando citas médicas...")

    # Obtener salas por especialidad
    salas_por_especialidad = obtener_salas_por_especialidad(hospital)

    # Calcular fechas futuras (a partir de mañana)
    fecha_base = datetime.now() + timedelta(days=1)
    fecha_base = fecha_base.replace(hour=10, minute=0, second=0, microsecond=0)

    # Programar cita cardiológica
    cita_cardiologica = cita_manager.programar_cita(
        pacientes[0],  # Paciente cardíaco
        obtener_medico_por_especialidad(medicos, EspecialidadMedica.CARDIOLOGIA),
        salas_por_especialidad[EspecialidadMedica.CARDIOLOGIA],
        fecha_base,
        Decimal("150000.00")
    )
    cita_cardiologica.set_observaciones("Paciente con antecedentes de hipertensión")
    cita_cardiologica.set_estado(EstadoCita.COMPLETADA)

    # Programar cita pediátrica
    fecha_pediatria = fecha_base + timedelta(days=1)
    fecha_pediatria = fecha_pediatria.replace(hour=14, minute=30)
    cita_pediatrica = cita_manager.programar_cita(
        pacientes[1],  # Paciente pediátrico
        obtener_medico_por_especialidad(medicos, EspecialidadMedica.PEDIATRIA),
        salas_por_especialidad[EspecialidadMedica.PEDIATRIA],
        fecha_pediatria,
        Decimal("80000.00")
    )
    cita_pediatrica.set_observaciones("Control de rutina - vacunas")
    cita_pediatrica.set_estado(EstadoCita.EN_CURSO)

    # Programar cita traumatológica
    fecha_trauma = fecha_base + timedelta(days=2)
    fecha_trauma = fecha_trauma.replace(hour=9, minute=15)
    cita_traumatologica = cita_manager.programar_cita(
        pacientes[2],  # Paciente traumatológico
        obtener_medico_por_especialidad(medicos, EspecialidadMedica.TRAUMATOLOGIA),
        salas_por_especialidad[EspecialidadMedica.TRAUMATOLOGIA],
        fecha_trauma,
        Decimal("120000.00")
    )
    cita_traumatologica.set_observaciones("Seguimiento post-fractura")

    print("Programadas 3 citas médicas exitosamente\n")


# ===== MÉTODOS AUXILIARES =====

def obtener_salas_por_especialidad(hospital: Hospital) -> Dict[EspecialidadMedica, Sala]:
    """Retorna un mapa de salas por especialidad."""
    salas_por_especialidad = {}

    for dep in hospital.get_departamentos():
        if dep.get_salas():
            salas_por_especialidad[dep.especialidad] = dep.get_salas()[0]

    return salas_por_especialidad


def obtener_medico_por_especialidad(medicos: List[Medico], especialidad: EspecialidadMedica) -> Medico:
    """Encuentra un médico con la especialidad especificada."""
    for medico in medicos:
        if medico.especialidad == especialidad:
            return medico
    return None


# ===== MÉTODOS DE VISUALIZACIÓN =====

def mostrar_informacion_completa(hospital: Hospital, cita_manager: CitaManager):
    """Muestra toda la información del sistema."""
    mostrar_informacion_hospital(hospital)
    mostrar_departamentos_y_personal(hospital)
    mostrar_pacientes_e_historias(hospital)
    mostrar_citas_programadas(hospital, cita_manager)


def mostrar_informacion_hospital(hospital: Hospital):
    """Muestra información general del hospital."""
    print("===== INFORMACIÓN DEL HOSPITAL =====")
    print(hospital)
    print(f"Departamentos: {len(hospital.get_departamentos())}")
    print(f"Pacientes registrados: {len(hospital.get_pacientes())}")
    print()


def mostrar_departamentos_y_personal(hospital: Hospital):
    """Muestra información de departamentos, médicos y salas."""
    print("===== DEPARTAMENTOS Y PERSONAL =====")
    for dep in hospital.get_departamentos():
        print(dep)

        print(f"  Médicos ({len(dep.get_medicos())}):")
        for medico in dep.get_medicos():
            print(f"    {medico}")

        print(f"  Salas ({len(dep.get_salas())}):")
        for sala in dep.get_salas():
            print(f"    {sala}")
        print()


def mostrar_pacientes_e_historias(hospital: Hospital):
    """Muestra información de pacientes y sus historias clínicas."""
    print("===== PACIENTES E HISTORIAS CLÍNICAS =====")
    for paciente in hospital.get_pacientes():
        print(paciente)
        historia = paciente.get_historia_clinica()
        print(f"  Historia: {historia.numero_historia} | Edad: {paciente.edad} años")

        if historia.diagnosticos:
            print(f"  Diagnósticos: {historia.diagnosticos}")
        if historia.tratamientos:
            print(f"  Tratamientos: {historia.tratamientos}")
        if historia.alergias:
            print(f"  Alergias: {historia.alergias}")
        print()


def mostrar_citas_programadas(hospital: Hospital, cita_manager: CitaManager):
    """Muestra las citas programadas de cada paciente."""
    print("===== CITAS PROGRAMADAS =====")

    for paciente in hospital.get_pacientes():
        citas_paciente = cita_manager.get_citas_por_paciente(paciente)
        if citas_paciente:
            print(f"Citas de {paciente.nombre_completo}:")
            for cita in citas_paciente:
                print(f"  {cita}")
                if cita.observaciones:
                    print(f"    Observaciones: {cita.observaciones}")
            print()


# ===== PERSISTENCIA DE DATOS =====

def probar_persistencia(cita_manager: CitaManager, pacientes: List[Paciente], medicos: List[Medico], hospital: Hospital):
    """Prueba la persistencia de citas en formato CSV."""
    print("===== PRUEBA DE PERSISTENCIA =====")

    try:
        # Guardar citas en archivo CSV
        archivo = "citas_hospital.csv"
        cita_manager.guardar_citas(archivo)
        print(f"[OK] Citas guardadas en {archivo}")

        # Probar carga desde archivo
        nuevo_cita_manager = CitaManager()
        pacientes_map = crear_mapa_pacientes(pacientes)
        medicos_map = crear_mapa_medicos(medicos)
        salas_map = crear_mapa_salas(hospital)

        nuevo_cita_manager.cargar_citas(archivo, pacientes_map, medicos_map, salas_map)
        print("[OK] Citas cargadas exitosamente desde archivo")

        # Verificar que se cargaron correctamente
        total_citas_cargadas = 0
        for paciente in pacientes:
            total_citas_cargadas += len(nuevo_cita_manager.get_citas_por_paciente(paciente))
        print(f"[OK] Total de citas cargadas: {total_citas_cargadas}")

    except Exception as e:
        print(f"[ERROR] Error en persistencia: {e}")

    print()


def crear_mapa_pacientes(pacientes: List[Paciente]) -> Dict[str, Paciente]:
    """Crea un mapa de pacientes por DNI."""
    return {p.dni: p for p in pacientes}


def crear_mapa_medicos(medicos: List[Medico]) -> Dict[str, Medico]:
    """Crea un mapa de médicos por DNI."""
    return {m.dni: m for m in medicos}


def crear_mapa_salas(hospital: Hospital) -> Dict[str, Sala]:
    """Crea un mapa de salas por número."""
    mapa = {}
    for dep in hospital.get_departamentos():
        for sala in dep.get_salas():
            mapa[sala.numero] = sala
    return mapa


# ===== PRUEBAS DE VALIDACIÓN =====

def ejecutar_pruebas_validacion(cita_manager: CitaManager, medicos: List[Medico], pacientes: List[Paciente], hospital: Hospital):
    """Ejecuta pruebas de validación de reglas de negocio."""
    print("===== PRUEBAS DE VALIDACIÓN =====")

    paciente_prueba = pacientes[0]
    medico_prueba = medicos[0]
    sala_prueba = hospital.get_departamentos()[0].get_salas()[0]

    # Prueba 1: Cita en el pasado
    probar_validacion_fecha_pasado(cita_manager, paciente_prueba, medico_prueba, sala_prueba)

    # Prueba 2: Costo negativo
    probar_validacion_costo_negativo(cita_manager, paciente_prueba, medico_prueba, sala_prueba)

    # Prueba 3: Especialidad incompatible
    probar_validacion_especialidad_incompatible(cita_manager, paciente_prueba, medicos, hospital)

    print()


def probar_validacion_fecha_pasado(cita_manager, paciente, medico, sala):
    """Prueba la validación de fecha en el pasado."""
    try:
        cita_manager.programar_cita(
            paciente, medico, sala,
            datetime.now() - timedelta(days=30),  # fecha pasada (relativa a hoy)
            Decimal("100000.00")
        )
        print("[ERROR] Se permitio cita en el pasado")
    except CitaException as e:
        print(f"[OK] Validacion fecha pasado: {e.message}")


def probar_validacion_costo_negativo(cita_manager, paciente, medico, sala):
    """Prueba la validación de costo negativo."""
    try:
        cita_manager.programar_cita(
            paciente, medico, sala,
            datetime.now() + timedelta(days=30),  # fecha futura: así se valida el COSTO, no la fecha
            Decimal("-50000.00")
        )
        print("[ERROR] Se permitio costo negativo")
    except CitaException as e:
        print(f"[OK] Validacion costo negativo: {e.message}")


def probar_validacion_especialidad_incompatible(cita_manager, paciente, medicos, hospital):
    """Prueba la validación de especialidades incompatibles."""
    try:
        # Intentar programar cardiólogo en sala de pediatría
        cardiologo = obtener_medico_por_especialidad(medicos, EspecialidadMedica.CARDIOLOGIA)
        sala_pediatria = obtener_sala_por_especialidad(hospital, EspecialidadMedica.PEDIATRIA)

        cita_manager.programar_cita(
            paciente, cardiologo, sala_pediatria,
            datetime.now() + timedelta(days=30),  # fecha futura: así se valida la ESPECIALIDAD, no la fecha
            Decimal("100000.00")
        )
        print("[ERROR] Se permitio especialidad incompatible")
    except CitaException as e:
        print(f"[OK] Validacion especialidad incompatible: {e.message}")


def obtener_sala_por_especialidad(hospital: Hospital, especialidad: EspecialidadMedica) -> Sala:
    """Encuentra una sala por especialidad."""
    for dep in hospital.get_departamentos():
        if dep.especialidad == especialidad:
            if dep.get_salas():
                return dep.get_salas()[0]
    return None


# ===== ESTADÍSTICAS FINALES =====

def mostrar_estadisticas_finales(hospital: Hospital):
    """Muestra estadísticas del sistema."""
    print("===== ESTADÍSTICAS FINALES =====")

    # Contadores generales
    total_departamentos = len(hospital.get_departamentos())
    total_pacientes = len(hospital.get_pacientes())

    total_medicos = sum(len(dep.get_medicos()) for dep in hospital.get_departamentos())
    total_salas = sum(len(dep.get_salas()) for dep in hospital.get_departamentos())

    print(f"Departamentos: {total_departamentos}")
    print(f"Médicos: {total_medicos}")
    print(f"Salas: {total_salas}")
    print(f"Pacientes: {total_pacientes}")

    # Distribución por tipo de sangre
    mostrar_distribucion_tipo_sangre(hospital)

    # Distribución por especialidad
    mostrar_distribucion_especialidades(hospital)


def mostrar_distribucion_tipo_sangre(hospital: Hospital):
    """Muestra la distribución de pacientes por tipo de sangre."""
    print("\nDistribución por tipo de sangre:")
    distribucion = defaultdict(int)

    for paciente in hospital.get_pacientes():
        distribucion[paciente.tipo_sangre] += 1

    # Ordenar por cantidad descendente
    items = sorted(distribucion.items(), key=lambda x: x[1], reverse=True)
    for tipo_sangre, cantidad in items:
        print(f"  {tipo_sangre.get_descripcion()}: {cantidad}")


def mostrar_distribucion_especialidades(hospital: Hospital):
    """Muestra la distribución por especialidad médica."""
    print("\nDistribución por especialidad:")
    for dep in hospital.get_departamentos():
        print(f"  {dep.especialidad.get_descripcion()}: "
              f"{len(dep.get_medicos())} médicos, "
              f"{len(dep.get_salas())} salas")


if __name__ == "__main__":
    main()