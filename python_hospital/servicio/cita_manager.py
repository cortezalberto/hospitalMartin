"""
Implementación del servicio de gestión de citas.

[HU-07] Programación de citas
[HU-08] Validación de disponibilidad
[HU-09] Validación de especialidades
[HU-10] Consulta de citas
[HU-11] Persistencia de datos

Manager Pattern: Coordinador central para operaciones de citas.
"""

from datetime import datetime, timedelta
from decimal import Decimal
from typing import List, Dict
from collections import defaultdict
from threading import Lock

from ..entidades import Paciente, Medico, Sala, Cita
from .cita_exception import CitaException


class CitaManager:
    """
    Gestor central de citas médicas con validaciones y persistencia.

    Implementa CitaService y proporciona:
    - Programación de citas con validaciones completas
    - Indexación triple (por paciente, médico, sala) para consultas O(1)
    - Verificación de disponibilidad con ventana de 2 horas
    - Persistencia en formato CSV
    - Thread-safety con locks

    Attributes:
        citas: Lista principal de todas las citas
        citas_por_paciente: Índice de citas por paciente (thread-safe)
        citas_por_medico: Índice de citas por médico (thread-safe)
        citas_por_sala: Índice de citas por sala (thread-safe)
    """

    def __init__(self):
        """Inicializa el gestor de citas con estructuras de datos vacías."""
        self.citas: List[Cita] = []
        self.citas_por_paciente: Dict[Paciente, List[Cita]] = {}
        self.citas_por_medico: Dict[Medico, List[Cita]] = {}
        self.citas_por_sala: Dict[Sala, List[Cita]] = {}
        self._lock = Lock()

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

        [HU-07] RN-07.1: Validar fecha futura
        [HU-07] RN-07.2: Validar costo positivo
        [HU-08] RN-08.1: Validar disponibilidad del médico (2 horas)
        [HU-08] RN-08.2: Validar disponibilidad de la sala (2 horas)
        [HU-09] RN-09.1: Validar compatibilidad de especialidades

        Args:
            paciente: Paciente de la cita
            medico: Médico asignado
            sala: Sala donde se realizará
            fecha_hora: Fecha y hora programada
            costo: Costo de la consulta

        Returns:
            La cita creada

        Raises:
            ValueError: Si paciente, medico o sala son nulos
            CitaException: Si hay errores de validación de negocio
        """
        # [HU-07] RN-07.5: la cita vincula exactamente un paciente, un médico y una sala
        if paciente is None:
            raise ValueError("El paciente no puede ser nulo")
        if medico is None:
            raise ValueError("El médico no puede ser nulo")
        if sala is None:
            raise ValueError("La sala no puede ser nula")

        with self._lock:
            # [HU-07] RN-07.1: Validar fecha futura
            self._validar_cita(fecha_hora, costo)

            # [HU-08] RN-08.1: Validar disponibilidad del médico
            if not self._es_medico_disponible(medico, fecha_hora):
                raise CitaException(
                    "El médico no está disponible en la fecha y hora solicitadas. "
                    "Debe haber al menos 2 horas entre citas."
                )

            # [HU-08] RN-08.2: Validar disponibilidad de la sala
            if not self._es_sala_disponible(sala, fecha_hora):
                raise CitaException(
                    "La sala no está disponible en la fecha y hora solicitadas. "
                    "Debe haber al menos 2 horas entre citas."
                )

            # [HU-09] RN-09.1: Validar compatibilidad de especialidades
            if medico.especialidad != sala.get_departamento().especialidad:
                raise CitaException(
                    f"La especialidad del médico ({medico.especialidad.get_descripcion()}) "
                    f"no coincide con el departamento de la sala "
                    f"({sala.get_departamento().especialidad.get_descripcion()})."
                )

            # Crear la cita
            cita = Cita(
                paciente=paciente,
                medico=medico,
                sala=sala,
                fecha_hora=fecha_hora,
                costo=costo,
                observaciones=observaciones
            )

            # Agregar a lista principal
            self.citas.append(cita)

            # Actualizar índices
            self._actualizar_indice_paciente(paciente, cita)
            self._actualizar_indice_medico(medico, cita)
            self._actualizar_indice_sala(sala, cita)

            # Actualizar relaciones bidireccionales
            paciente.add_cita(cita)
            medico.add_cita(cita)
            sala.add_cita(cita)

            return cita

    def _validar_cita(self, fecha_hora: datetime, costo: Decimal) -> None:
        """
        Valida los parámetros básicos de una cita.

        [HU-07] RN-07.1: No se pueden programar citas en el pasado
        [HU-07] RN-07.2: El costo debe ser mayor que cero

        Args:
            fecha_hora: Fecha y hora de la cita
            costo: Costo de la cita

        Raises:
            CitaException: Si la validación falla
        """
        if fecha_hora < datetime.now():
            raise CitaException("No se puede programar una cita en el pasado.")

        if costo <= Decimal('0'):
            raise CitaException("El costo debe ser mayor que cero.")

    def _es_medico_disponible(self, medico: Medico, fecha_hora: datetime) -> bool:
        """
        Verifica si el médico está disponible en la fecha y hora solicitada.

        [HU-08] RN-08.1: Ventana mínima de 2 horas entre citas del médico

        Args:
            medico: Médico a verificar
            fecha_hora: Fecha y hora propuesta

        Returns:
            True si el médico está disponible, False en caso contrario
        """
        citas_existentes = self.citas_por_medico.get(medico, [])

        for cita_existente in citas_existentes:
            diferencia = abs((cita_existente.fecha_hora - fecha_hora).total_seconds() / 3600)

            if diferencia < 2:
                return False

        return True

    def _es_sala_disponible(self, sala: Sala, fecha_hora: datetime) -> bool:
        """
        Verifica si la sala está disponible en la fecha y hora solicitada.

        [HU-08] RN-08.2: Ventana mínima de 2 horas entre citas de la sala

        Args:
            sala: Sala a verificar
            fecha_hora: Fecha y hora propuesta

        Returns:
            True si la sala está disponible, False en caso contrario
        """
        citas_existentes = self.citas_por_sala.get(sala, [])

        for cita_existente in citas_existentes:
            diferencia = abs((cita_existente.fecha_hora - fecha_hora).total_seconds() / 3600)

            if diferencia < 2:
                return False

        return True

    def _actualizar_indice_paciente(self, paciente: Paciente, cita: Cita) -> None:
        """
        Actualiza el índice de citas por paciente.

        Args:
            paciente: Paciente de la cita
            cita: Cita a agregar al índice
        """
        if paciente not in self.citas_por_paciente:
            self.citas_por_paciente[paciente] = []
        self.citas_por_paciente[paciente].append(cita)

    def _actualizar_indice_medico(self, medico: Medico, cita: Cita) -> None:
        """
        Actualiza el índice de citas por médico.

        Args:
            medico: Médico de la cita
            cita: Cita a agregar al índice
        """
        if medico not in self.citas_por_medico:
            self.citas_por_medico[medico] = []
        self.citas_por_medico[medico].append(cita)

    def _actualizar_indice_sala(self, sala: Sala, cita: Cita) -> None:
        """
        Actualiza el índice de citas por sala.

        Args:
            sala: Sala de la cita
            cita: Cita a agregar al índice
        """
        if sala not in self.citas_por_sala:
            self.citas_por_sala[sala] = []
        self.citas_por_sala[sala].append(cita)

    def get_citas_por_paciente(self, paciente: Paciente) -> List[Cita]:
        """
        Obtiene todas las citas de un paciente.

        [HU-10] Consulta de citas con complejidad O(1)

        Args:
            paciente: Paciente a consultar

        Returns:
            Lista inmutable de citas del paciente
        """
        citas_paciente = self.citas_por_paciente.get(paciente, [])
        return citas_paciente.copy()

    def get_citas_por_medico(self, medico: Medico) -> List[Cita]:
        """
        Obtiene todas las citas de un médico.

        Args:
            medico: Médico a consultar

        Returns:
            Lista inmutable de citas del médico
        """
        citas_medico = self.citas_por_medico.get(medico, [])
        return citas_medico.copy()

    def get_citas_por_sala(self, sala: Sala) -> List[Cita]:
        """
        Obtiene todas las citas de una sala.

        Args:
            sala: Sala a consultar

        Returns:
            Lista inmutable de citas de la sala
        """
        citas_sala = self.citas_por_sala.get(sala, [])
        return citas_sala.copy()

    def guardar_citas(self, filename: str) -> None:
        """
        Guarda todas las citas en un archivo CSV.

        [HU-11] Persistencia de datos
        Formato: DNI_Paciente,DNI_Medico,Numero_Sala,FechaHora,Costo,Estado,Observaciones

        Args:
            filename: Nombre del archivo CSV

        Raises:
            IOError: Si ocurre un error de escritura
        """
        with open(filename, 'w', encoding='utf-8') as file:
            for cita in self.citas:
                file.write(cita.to_csv_string() + '\n')

    def cargar_citas(
        self,
        filename: str,
        pacientes: Dict[str, Paciente],
        medicos: Dict[str, Medico],
        salas: Dict[str, Sala]
    ) -> None:
        """
        Carga citas desde un archivo CSV.

        [HU-11] Persistencia de datos

        Args:
            filename: Nombre del archivo CSV
            pacientes: Mapa de pacientes por DNI
            medicos: Mapa de médicos por DNI
            salas: Mapa de salas por número

        Raises:
            IOError: Si ocurre un error de lectura
            CitaException: Si hay errores en el formato o referencias
        """
        with self._lock:
            # Limpiar datos existentes
            self.citas.clear()
            self.citas_por_paciente.clear()
            self.citas_por_medico.clear()
            self.citas_por_sala.clear()

            # Leer archivo CSV
            with open(filename, 'r', encoding='utf-8') as file:
                for linea in file:
                    linea = linea.strip()
                    if not linea:
                        continue

                    try:
                        cita = Cita.from_csv_string(linea, pacientes, medicos, salas)

                        # Agregar a lista principal
                        self.citas.append(cita)

                        # Reconstruir índices
                        self._actualizar_indice_paciente(cita.paciente, cita)
                        self._actualizar_indice_medico(cita.medico, cita)
                        self._actualizar_indice_sala(cita.sala, cita)

                        # Mantener las relaciones bidireccionales (simetría con programar_cita):
                        # tras cargar, paciente/medico/sala.get_citas() también reflejan la cita.
                        cita.paciente.add_cita(cita)
                        cita.medico.add_cita(cita)
                        cita.sala.add_cita(cita)

                    except (ValueError, CitaException) as e:
                        print(f"Error al cargar cita desde CSV: {linea} - {e}")
                        raise CitaException(f"Error al cargar cita: {e}")