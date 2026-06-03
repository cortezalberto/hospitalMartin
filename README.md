# 🏥 Sistema de Gestión Hospitalaria

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-Academic-green.svg)]()
[![Status](https://img.shields.io/badge/status-Production%20Ready-brightgreen.svg)]()

Sistema completo de gestión hospitalaria implementado en Python, diseñado para administrar citas médicas, pacientes, médicos, departamentos y registros clínicos de manera integral.

---

## 📋 Tabla de Contenidos

- [Descripción](#-descripción)
- [Características](#-características-principales)
- [Arquitectura](#️-arquitectura-del-sistema)
- [Instalación](#-instalación-y-configuración)
- [Uso Rápido](#-uso-rápido)
- [Documentación Técnica](#-documentación-técnica)
- [Ejemplos de Uso](#-ejemplos-de-uso)
- [Validaciones](#-reglas-de-negocio-y-validaciones)
- [Persistencia](#-persistencia-de-datos)
- [Patrones de Diseño](#-patrones-de-diseño)
- [Pruebas](#-pruebas-y-validación)
- [Roadmap](#-roadmap)
- [Contribución](#-contribución)
- [Licencia](#-licencia)

---

## 🎯 Descripción

Este sistema implementa un **modelo de dominio completo** para la gestión hospitalaria, siguiendo **12 historias de usuario** con validaciones exhaustivas de reglas de negocio. Utiliza Python 3.8+ con arquitectura limpia, patrones de diseño modernos y preparación para concurrencia.

### Caso de Uso Principal

El sistema permite:
- ✅ **Gestionar** la estructura organizativa de un hospital (departamentos, salas, personal)
- ✅ **Registrar** médicos con especialidades y pacientes con historias clínicas
- ✅ **Programar** citas médicas con validaciones de disponibilidad y compatibilidad
- ✅ **Consultar** información del sistema mediante índices optimizados (O(1))
- ✅ **Persistir** datos en formato CSV para interoperabilidad

---

## ✨ Características Principales

### Funcionalidades Core

| Funcionalidad | Descripción | Estado |
|--------------|-------------|--------|
| **Gestión Hospitalaria** | Administración de hospital, departamentos y salas | ✅ Completo |
| **Registro de Personal** | Médicos con matrículas y especialidades | ✅ Completo |
| **Registro de Pacientes** | Pacientes con historias clínicas auto-generadas | ✅ Completo |
| **Sistema de Citas** | Programación con validaciones complejas | ✅ Completo |
| **Validación de Disponibilidad** | Verificación de conflictos temporales (2 horas) | ✅ Completo |
| **Validación de Especialidades** | Coincidencia médico-departamento-sala | ✅ Completo |
| **Persistencia CSV** | Guardado/carga de citas médicas | ✅ Completo |
| **Consultas Optimizadas** | Índices por paciente, médico y sala (O(1)) | ✅ Completo |
| **Thread-Safety** | Gestión segura de concurrencia | ✅ Completo |
| **Gestión de Estados** | 5 estados de cita con transiciones | ✅ Completo |

### Características Técnicas

- 🔒 **Thread-safe**: Uso de `threading.Lock` para operaciones concurrentes
- 🚀 **Alto Rendimiento**: Índices hash para consultas O(1)
- 📊 **Validaciones Exhaustivas**: 5+ reglas de negocio implementadas
- 🎨 **Patrones de Diseño**: Service, Strategy, Template Method, Manager
- 📝 **Type Hints Completos**: Documentación de tipos en todas las funciones
- 🔍 **Trazabilidad**: Código anotado con referencias a historias de usuario
- 💾 **Persistencia Flexible**: CSV con potencial para bases de datos
- 🧪 **Auto-Documentado**: Docstrings en todas las clases y métodos

---

## 🏗️ Arquitectura del Sistema

### Estructura del Proyecto

```
tupadp2-main/
├── README.md                       # Este archivo (documentación principal)
├── CLAUDE.md                       # Guía para desarrollo con Claude Code
├── citas_hospital.csv              # Datos de citas (generado)
│
└── python_hospital/                # 📦 Paquete principal
    │
    ├── entidades/                  # 🏛️ Capa de Dominio
    │   ├── __init__.py             # Exports principales
    │   │
    │   ├── tipo_sangre.py          # Enum: 8 tipos sanguíneos (A+, B+, ...)
    │   ├── especialidad_medica.py  # Enum: 12 especialidades médicas
    │   ├── estado_cita.py          # Enum: 5 estados de cita
    │   │
    │   ├── matricula.py            # Value Object: Validación MP-NNNNNN
    │   ├── persona.py              # Clase abstracta base (Template Method)
    │   ├── paciente.py             # Entidad: Hereda de Persona
    │   ├── medico.py               # Entidad: Hereda de Persona
    │   │
    │   ├── historia_clinica.py     # Entidad: HC-{DNI}-{AÑO}
    │   ├── sala.py                 # Entidad: Espacios físicos
    │   ├── departamento.py         # Entidad: Organización por especialidad
    │   ├── hospital.py             # Entidad raíz: Agregador principal
    │   └── cita.py                 # Entidad: Cita médica con serialización
    │
    ├── servicio/                   # ⚙️ Capa de Servicios
    │   ├── __init__.py
    │   ├── cita_exception.py       # Excepción personalizada
    │   ├── cita_service.py         # Protocol (Interface)
    │   └── cita_manager.py         # Implementación del servicio
    │
    ├── main.py                     # 🚀 Punto de entrada y demo
    ├── requirements.txt            # 📋 Dependencias (Pydantic 2.x)
    ├── README.md                   # Documentación del paquete
    └── CLAUDE.md                   # Notas de desarrollo Python
```

### Diagrama de Capas

```
┌─────────────────────────────────────────────────────────┐
│                    main.py (Demo)                       │
└─────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────┐
│              Capa de Servicios (servicio/)              │
│  ┌───────────────────────────────────────────────────┐  │
│  │  CitaService (Protocol) ← CitaManager             │  │
│  │  - programar_cita()                               │  │
│  │  - get_citas_por_paciente()                       │  │
│  │  - guardar_citas() / cargar_citas()               │  │
│  │  + Validaciones de negocio                        │  │
│  │  + Índices hash (triple indexación)               │  │
│  │  + Thread-safety (Lock)                           │  │
│  └───────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────┐
│            Capa de Dominio (entidades/)                 │
│  ┌───────────────────────────────────────────────────┐  │
│  │  Entidades:                                       │  │
│  │  • Hospital → Departamento → Sala                 │  │
│  │  • Persona → Medico / Paciente                    │  │
│  │  • HistoriaClinica, Cita, Matricula              │  │
│  │                                                   │  │
│  │  Enums:                                           │  │
│  │  • TipoSangre, EspecialidadMedica, EstadoCita    │  │
│  │                                                   │  │
│  │  Validaciones:                                    │  │
│  │  • DNI: 7-8 dígitos                              │  │
│  │  • Matrícula: MP-\d{4,6}                         │  │
│  │  • Strings no vacíos, fechas válidas             │  │
│  └───────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
```

### Modelo de Dominio

```mermaid
classDiagram
    Persona <|-- Paciente
    Persona <|-- Medico
    Hospital "1" *-- "many" Departamento
    Hospital "1" *-- "many" Paciente
    Departamento "1" *-- "many" Sala
    Departamento "1" *-- "many" Medico
    Paciente "1" -- "1" HistoriaClinica
    Cita "many" -- "1" Paciente
    Cita "many" -- "1" Medico
    Cita "many" -- "1" Sala

    class Persona {
        <<abstract>>
        +nombre: str
        +apellido: str
        +dni: str
        +fecha_nacimiento: date
        +tipo_sangre: TipoSangre
        +nombre_completo: str
        +edad: int
    }

    class Paciente {
        +telefono: str
        +direccion: str
        +historia_clinica: HistoriaClinica
        +citas: List[Cita]
    }

    class Medico {
        +matricula: Matricula
        +especialidad: EspecialidadMedica
        +citas: List[Cita]
    }

    class Cita {
        +fecha_hora: datetime
        +costo: Decimal
        +estado: EstadoCita
        +observaciones: str
        +set_estado()
        +to_csv_string()
    }
```

---

## 🚀 Instalación y Configuración

### Requisitos del Sistema

- **Python**: 3.8 o superior
- **Sistema Operativo**: Windows, Linux, macOS
- **Dependencias Externas**: **Pydantic 2.x** (las entidades son modelos Pydantic)

### Verificar Versión de Python

```bash
python --version
# Debe mostrar: Python 3.8.x o superior
```

### Instalación

```bash
# 1. Clonar o descargar el repositorio
cd tupadp2-main

# 2. Verificar estructura del proyecto
ls python_hospital/
# Debe mostrar: entidades/ servicio/ main.py requirements.txt ...

# 3. (Opcional) Crear entorno virtual
python -m venv venv

# 4. (Opcional) Activar entorno virtual
# En Windows:
venv\Scripts\activate
# En Linux/Mac:
source venv/bin/activate

# 5. Instalar dependencias (Pydantic 2.x es obligatorio)
pip install -r python_hospital/requirements.txt
```

---

## 💻 Uso Rápido

### Ejecución del Demo

```bash
# Desde la raíz del repositorio (la carpeta que contiene a python_hospital/)
python -m python_hospital.main

# NOTA: el paquete usa imports relativos, así que se ejecuta como módulo (-m).
# `cd python_hospital && python main.py` falla con:
#   ImportError: attempted relative import with no known parent package
```

### Salida Esperada

```
===== SISTEMA DE GESTIÓN HOSPITALARIA =====

Inicializando hospital y departamentos...
Hospital inicializado con 3 departamentos

Registrando médicos especialistas...
Registrados 3 médicos especialistas

Registrando pacientes...
Registrados 3 pacientes con historias clínicas

Programando citas médicas...
Programadas 3 citas médicas exitosamente

===== INFORMACIÓN DEL HOSPITAL =====
Hospital{nombre='Hospital Central', direccion='Av. Libertador 1234'}
Departamentos: 3
Pacientes registrados: 3

[... más información del sistema ...]

===== PRUEBA DE PERSISTENCIA =====
[OK] Citas guardadas en citas_hospital.csv
[OK] Citas cargadas exitosamente desde archivo
[OK] Total de citas cargadas: 3

===== PRUEBAS DE VALIDACIÓN =====
[OK] Validacion fecha pasado: No se puede programar una cita en el pasado.
[OK] Validacion costo negativo: El costo debe ser mayor que cero.
[OK] Validacion especialidad incompatible: La especialidad del médico...

===== ESTADÍSTICAS FINALES =====
Departamentos: 3
Médicos: 3
Salas: 4
Pacientes: 3

===== SISTEMA EJECUTADO EXITOSAMENTE =====
```

### Artefactos Generados

Después de la ejecución, se generará:
- **`citas_hospital.csv`**: Archivo con las citas programadas en formato CSV

---

## 📚 Documentación Técnica

### Entidades del Sistema

#### 1. **Persona (Clase Abstracta)**

Clase base para Medico y Paciente (patrón Template Method).

```python
from datetime import date
from python_hospital.entidades import Persona, TipoSangre

# No se puede instanciar directamente (es abstracta)
# persona = Persona(...)  # ❌ Error
```

**Atributos:**
- `nombre`: str (obligatorio, no vacío)
- `apellido`: str (obligatorio, no vacío)
- `dni`: str (7-8 dígitos, regex: `^\d{7,8}$`)
- `fecha_nacimiento`: date (obligatorio)
- `tipo_sangre`: TipoSangre (enum)

**Propiedades calculadas:**
- `nombre_completo`: str → `"{nombre} {apellido}"`
- `edad`: int → Calculada a partir de fecha_nacimiento

**Validaciones:**
- Todos los campos son obligatorios
- Strings se limpian con `strip()`
- DNI debe tener formato correcto

---

#### 2. **Paciente**

Hereda de Persona. Representa pacientes del hospital.

```python
from datetime import date
from decimal import Decimal
from python_hospital.entidades import Paciente, TipoSangre

paciente = Paciente(
    nombre="María",
    apellido="López",
    dni="11111111",
    fecha_nacimiento=date(1985, 5, 15),
    tipo_sangre=TipoSangre.A_POSITIVO,
    telefono="011-1111-1111",
    direccion="Calle Falsa 123"
)

# Historia clínica se auto-genera en formato HC-{DNI}-{AÑO}
print(paciente.historia_clinica.numero_historia)  # HC-11111111-2025

# Agregar información médica
paciente.historia_clinica.agregar_diagnostico("Hipertensión arterial")
paciente.historia_clinica.agregar_tratamiento("Enalapril 10mg")
paciente.historia_clinica.agregar_alergia("Penicilina")
```

**Atributos adicionales:**
- `telefono`: str (opcional)
- `direccion`: str (opcional)
- `historia_clinica`: HistoriaClinica (auto-generada)
- `hospital`: Hospital (referencia bidireccional)
- `citas`: List[Cita] (lista de citas)

---

#### 3. **Medico**

Hereda de Persona. Representa médicos del hospital.

```python
from datetime import date
from python_hospital.entidades import Medico, Matricula, EspecialidadMedica, TipoSangre

medico = Medico(
    nombre="Carlos",
    apellido="González",
    dni="12345678",
    fecha_nacimiento=date(1975, 3, 20),
    tipo_sangre=TipoSangre.O_POSITIVO,
    matricula=Matricula("MP-12345"),
    especialidad=EspecialidadMedica.CARDIOLOGIA
)

print(medico.matricula.numero)  # MP-12345
print(medico.especialidad.get_descripcion())  # Cardiología
```

**Atributos adicionales:**
- `matricula`: Matricula (formato MP-NNNNNN)
- `especialidad`: EspecialidadMedica (enum)
- `departamento`: Departamento (referencia bidireccional)
- `citas`: List[Cita] (lista de citas)

**Validaciones:**
- Matrícula debe tener formato `MP-\d{4,6}`
- Especialidad debe coincidir con departamento al asignarse

---

#### 4. **Hospital**

Entidad raíz que contiene departamentos y pacientes.

```python
from python_hospital.entidades import Hospital, Departamento, EspecialidadMedica

hospital = Hospital(
    nombre="Hospital Central",
    direccion="Av. Libertador 1234",
    telefono="011-4567-8901"
)

# Crear y agregar departamento
depto_cardio = Departamento(
    nombre="Cardiología",
    especialidad=EspecialidadMedica.CARDIOLOGIA
)
hospital.agregar_departamento(depto_cardio)

# Agregar paciente
hospital.agregar_paciente(paciente)

# Consultas
print(f"Total departamentos: {len(hospital.get_departamentos())}")
print(f"Total pacientes: {len(hospital.get_pacientes())}")
```

**Métodos principales:**
- `agregar_departamento()`: Agrega un departamento (valida nombre único y setea la relación)
- `agregar_paciente()`: Registra paciente en el hospital
- `get_departamentos()`: Retorna copia de lista de departamentos
- `get_pacientes()`: Retorna copia de lista de pacientes

---

#### 5. **Departamento**

Organiza el hospital por especialidades médicas.

```python
from python_hospital.entidades import Departamento, EspecialidadMedica

departamento = Departamento(
    nombre="Cardiología",
    especialidad=EspecialidadMedica.CARDIOLOGIA
)

# Crear salas
sala_101 = departamento.crear_sala(
    numero="CARD-101",
    tipo="Consultorio"
)

sala_102 = departamento.crear_sala(
    numero="CARD-102",
    tipo="Quirófano"
)

# Agregar médico (debe tener especialidad compatible)
departamento.agregar_medico(medico)  # ✅ OK si medico.especialidad == CARDIOLOGIA

# Consultas
print(f"Médicos: {len(departamento.get_medicos())}")
print(f"Salas: {len(departamento.get_salas())}")
```

**Reglas de Negocio:**
- Especialidad del departamento es **inmutable** (RN-02.1)
- Solo médicos con especialidad compatible (RN-02.2)
- Debe tener al menos una sala (RN-02.3)

---

#### 6. **Sala**

Espacios físicos donde se realizan consultas.

```python
from python_hospital.entidades import Sala

sala = Sala(
    numero="CARD-101",
    tipo="Consultorio"
)

# Pertenece a un departamento exclusivo
departamento.agregar_sala(sala)

# Consultar citas en la sala
citas_sala = sala.get_citas()
```

**Reglas de Negocio:**
- Pertenece exclusivamente a un departamento (RN-06.1)
- Número de sala es **inmutable** (RN-06.2)

---

#### 7. **Cita**

Cita médica que vincula paciente, médico, sala y horario.

```python
from datetime import datetime
from decimal import Decimal
from python_hospital.entidades import Cita, EstadoCita

cita = Cita(
    paciente=paciente,
    medico=medico,
    sala=sala,
    fecha_hora=datetime(2025, 10, 1, 10, 0),
    costo=Decimal("150000.00"),
    estado=EstadoCita.PROGRAMADA,
    observaciones="Paciente con antecedentes de hipertensión"
)

# Cambiar estado
cita.set_estado(EstadoCita.COMPLETADA)

# Serializar a CSV
csv_string = cita.to_csv_string()
# "11111111,12345678,CARD-101,2025-10-01T10:00:00,150000.00,COMPLETADA,..."
```

**Estados disponibles:**
- `PROGRAMADA`: Cita confirmada y pendiente
- `EN_CURSO`: Cita actualmente en progreso
- `COMPLETADA`: Cita finalizada exitosamente
- `CANCELADA`: Cita cancelada por paciente/médico
- `NO_ASISTIO`: Paciente no asistió a la cita

---

### Enumeraciones

#### TipoSangre

```python
from python_hospital.entidades import TipoSangre

# 8 tipos sanguíneos disponibles
TipoSangre.A_POSITIVO      # A+
TipoSangre.A_NEGATIVO      # A-
TipoSangre.B_POSITIVO      # B+
TipoSangre.B_NEGATIVO      # B-
TipoSangre.AB_POSITIVO     # AB+
TipoSangre.AB_NEGATIVO     # AB-
TipoSangre.O_POSITIVO      # O+
TipoSangre.O_NEGATIVO      # O-

# Obtener descripción
TipoSangre.A_POSITIVO.get_descripcion()  # "A Positivo"
```

#### EspecialidadMedica

```python
from python_hospital.entidades import EspecialidadMedica

# 12 especialidades médicas
EspecialidadMedica.CARDIOLOGIA       # Cardiología
EspecialidadMedica.PEDIATRIA         # Pediatría
EspecialidadMedica.TRAUMATOLOGIA     # Traumatología
EspecialidadMedica.NEUROLOGIA        # Neurología
EspecialidadMedica.CIRUGIA_GENERAL   # Cirugía General
EspecialidadMedica.DERMATOLOGIA      # Dermatología
EspecialidadMedica.OFTALMOLOGIA      # Oftalmología
EspecialidadMedica.PSIQUIATRIA       # Psiquiatría
EspecialidadMedica.GINECOLOGIA       # Ginecología
EspecialidadMedica.UROLOGIA          # Urología
EspecialidadMedica.ANESTESIOLOGIA    # Anestesiología
EspecialidadMedica.MEDICINA_GENERAL  # Medicina General

# Obtener código y descripción
esp = EspecialidadMedica.CARDIOLOGIA
print(esp.codigo)              # "CARD"
print(esp.get_descripcion())   # "Cardiología"
```

---

### Servicio: CitaManager

Servicio principal para gestión de citas con validaciones completas.

```python
from python_hospital.servicio import CitaManager
from datetime import datetime
from decimal import Decimal

# Crear gestor de citas
cita_manager = CitaManager()

# Programar cita (con todas las validaciones)
try:
    cita = cita_manager.programar_cita(
        paciente=paciente,
        medico=medico,
        sala=sala,
        fecha_hora=datetime(2025, 10, 1, 10, 0),
        costo=Decimal("150000.00"),
        observaciones="Control de rutina"
    )
    print(f"Cita programada exitosamente: {cita}")
except CitaException as e:
    print(f"Error al programar cita: {e}")

# Consultar citas por paciente (O(1))
citas_paciente = cita_manager.get_citas_por_paciente(paciente)

# Consultar citas por médico (O(1))
citas_medico = cita_manager.get_citas_por_medico(medico)

# Consultar citas por sala (O(1))
citas_sala = cita_manager.get_citas_por_sala(sala)

# Guardar citas a CSV
cita_manager.guardar_citas("citas_hospital.csv")

# Cargar citas desde CSV
pacientes_map = {p.dni: p for p in pacientes}
medicos_map = {m.dni: m for m in medicos}
salas_map = {s.numero: s for s in salas}

cita_manager.cargar_citas(
    "citas_hospital.csv",
    pacientes_map,
    medicos_map,
    salas_map
)
```

**Validaciones implementadas:**
1. ✅ Fecha debe ser en el futuro
2. ✅ Costo debe ser positivo (> 0)
3. ✅ Médico disponible (2 horas mínimo entre citas)
4. ✅ Sala disponible (2 horas mínimo entre usos)
5. ✅ Especialidad del médico coincide con departamento de la sala

---

## 📝 Ejemplos de Uso

### Ejemplo 1: Crear Hospital Completo

```python
from datetime import date
from decimal import Decimal
from python_hospital.entidades import (
    Hospital, Departamento, Sala, Medico, Paciente,
    Matricula, EspecialidadMedica, TipoSangre
)

# 1. Crear hospital
hospital = Hospital(
    nombre="Hospital Central",
    direccion="Av. Libertador 1234",
    telefono="011-4567-8901"
)

# 2. Crear departamento
depto_cardio = Departamento(
    nombre="Cardiología",
    especialidad=EspecialidadMedica.CARDIOLOGIA
)
hospital.agregar_departamento(depto_cardio)

# 3. Crear salas en el departamento
sala_101 = depto_cardio.crear_sala("CARD-101", "Consultorio")
sala_102 = depto_cardio.crear_sala("CARD-102", "Quirófano")

# 4. Registrar médico
medico = Medico(
    nombre="Carlos",
    apellido="González",
    dni="12345678",
    fecha_nacimiento=date(1975, 3, 20),
    tipo_sangre=TipoSangre.O_POSITIVO,
    matricula=Matricula("MP-12345"),
    especialidad=EspecialidadMedica.CARDIOLOGIA
)
depto_cardio.agregar_medico(medico)

# 5. Registrar paciente
paciente = Paciente(
    nombre="María",
    apellido="López",
    dni="11111111",
    fecha_nacimiento=date(1985, 5, 15),
    tipo_sangre=TipoSangre.A_POSITIVO,
    telefono="011-1111-1111",
    direccion="Calle Falsa 123"
)
hospital.agregar_paciente(paciente)

# 6. Agregar datos a historia clínica
paciente.historia_clinica.agregar_diagnostico("Hipertensión arterial")
paciente.historia_clinica.agregar_tratamiento("Enalapril 10mg")
paciente.historia_clinica.agregar_alergia("Penicilina")

print(f"Hospital configurado: {hospital.nombre}")
print(f"Departamentos: {len(hospital.get_departamentos())}")
print(f"Médicos en {depto_cardio.nombre}: {len(depto_cardio.get_medicos())}")
print(f"Pacientes: {len(hospital.get_pacientes())}")
```

### Ejemplo 2: Programar Citas con Validaciones

```python
from datetime import datetime, timedelta
from decimal import Decimal
from python_hospital.servicio import CitaManager, CitaException

# Crear gestor
cita_manager = CitaManager()

# Programar primera cita (✅ exitosa)
try:
    cita1 = cita_manager.programar_cita(
        paciente=paciente,
        medico=medico,
        sala=sala_101,
        fecha_hora=datetime.now() + timedelta(days=1, hours=10),
        costo=Decimal("150000.00"),
        observaciones="Control de presión arterial"
    )
    print(f"✅ Cita programada: {cita1.fecha_hora}")
except CitaException as e:
    print(f"❌ Error: {e}")

# Intentar programar cita muy cercana (❌ falla validación)
try:
    cita2 = cita_manager.programar_cita(
        paciente=paciente,
        medico=medico,  # Mismo médico
        sala=sala_102,
        fecha_hora=datetime.now() + timedelta(days=1, hours=11),  # Solo 1 hora después
        costo=Decimal("100000.00")
    )
except CitaException as e:
    print(f"❌ Validación correcta: {e}")
    # "El médico no está disponible en ese horario..."

# Programar con 2+ horas de diferencia (✅ exitosa)
cita3 = cita_manager.programar_cita(
    paciente=paciente,
    medico=medico,
    sala=sala_102,
    fecha_hora=datetime.now() + timedelta(days=1, hours=14),  # 4 horas después
    costo=Decimal("100000.00")
)
print(f"✅ Segunda cita programada: {cita3.fecha_hora}")
```

### Ejemplo 3: Consultas Optimizadas

```python
# Todas las consultas son O(1) gracias a los índices hash

# Obtener todas las citas de un paciente
citas_maria = cita_manager.get_citas_por_paciente(paciente)
print(f"María tiene {len(citas_maria)} citas programadas")

# Obtener todas las citas de un médico
citas_doctor = cita_manager.get_citas_por_medico(medico)
print(f"Dr. González tiene {len(citas_doctor)} citas")

# Obtener todas las citas en una sala
citas_sala = cita_manager.get_citas_por_sala(sala_101)
print(f"Sala CARD-101 tiene {len(citas_sala)} citas programadas")

# Obtener todas las citas del sistema (no hay método dedicado: usar el atributo .citas)
todas_citas = cita_manager.citas
print(f"Total de citas en el sistema: {len(todas_citas)}")
```

### Ejemplo 4: Persistencia CSV

```python
# Guardar citas a archivo CSV
try:
    cita_manager.guardar_citas("citas_hospital.csv")
    print("✅ Citas guardadas en CSV")
except Exception as e:
    print(f"❌ Error al guardar: {e}")

# Cargar citas desde archivo CSV
# Primero crear mapeos de entidades
pacientes_map = {p.dni: p for p in hospital.get_pacientes()}
medicos_map = {}
salas_map = {}

for depto in hospital.get_departamentos():
    for medico in depto.get_medicos():
        medicos_map[medico.dni] = medico
    for sala in depto.get_salas():
        salas_map[sala.numero] = sala

# Cargar citas
try:
    citas_cargadas = cita_manager.cargar_citas(
        "citas_hospital.csv",
        pacientes_map,
        medicos_map,
        salas_map
    )
    print(f"✅ Se cargaron {len(citas_cargadas)} citas desde CSV")
except Exception as e:
    print(f"❌ Error al cargar: {e}")
```

### Ejemplo 5: Gestión de Estados

```python
from python_hospital.entidades import EstadoCita

# Programar cita (estado inicial: PROGRAMADA)
cita = cita_manager.programar_cita(...)
print(f"Estado inicial: {cita.estado.get_descripcion()}")

# Marcar como en curso
cita.set_estado(EstadoCita.EN_CURSO)
print(f"Estado actual: {cita.estado.get_descripcion()}")

# Completar la cita
cita.set_estado(EstadoCita.COMPLETADA)
print(f"Estado final: {cita.estado.get_descripcion()}")

# Estados disponibles:
# - PROGRAMADA: Cita confirmada y pendiente
# - EN_CURSO: Cita actualmente en progreso
# - COMPLETADA: Cita finalizada exitosamente
# - CANCELADA: Cita cancelada
# - NO_ASISTIO: Paciente no asistió
```

---

## ✅ Reglas de Negocio y Validaciones

### Validaciones de Entidades

| Entidad | Campo | Regla | Ejemplo Válido | Ejemplo Inválido |
|---------|-------|-------|----------------|------------------|
| Persona | dni | 7-8 dígitos | "12345678" | "123" |
| Medico | matricula | MP-\d{4,6} | "MP-12345" | "M-123" |
| Cita | fecha_hora | Futuro | 2025-10-01 | 2024-01-01 |
| Cita | costo | > 0 | 150000.00 | -100 |
| Departamento | especialidad | Inmutable | CARDIOLOGIA | - |

### Validaciones de Citas (CitaManager)

#### 1. Validación Temporal [HU-07]

```python
# ✅ Válido: Fecha futura
fecha_valida = datetime.now() + timedelta(days=1)
cita = cita_manager.programar_cita(..., fecha_hora=fecha_valida, ...)

# ❌ Inválido: Fecha pasada
fecha_invalida = datetime.now() - timedelta(days=1)
# Lanza: CitaException("No se puede programar una cita en el pasado")
```

#### 2. Validación de Costo [HU-07]

```python
# ✅ Válido: Costo positivo
cita = cita_manager.programar_cita(..., costo=Decimal("150000.00"), ...)

# ❌ Inválido: Costo cero o negativo
# Lanza: CitaException("El costo debe ser mayor que cero")
```

#### 3. Validación de Disponibilidad del Médico [HU-08]

```python
# Cita 1: 2025-10-01 10:00
cita1 = cita_manager.programar_cita(medico=doctor, fecha_hora=...)

# ✅ Válido: 2 horas después (12:00)
cita2 = cita_manager.programar_cita(
    medico=doctor,
    fecha_hora=datetime(2025, 10, 1, 12, 0),
    ...
)

# ❌ Inválido: 1 hora después (11:00)
# Lanza: CitaException("El médico no está disponible en ese horario.
#                       Debe haber al menos 2 horas entre citas.")
```

#### 4. Validación de Disponibilidad de Sala [HU-08]

```python
# Cita 1: Sala CARD-101 a las 10:00
cita1 = cita_manager.programar_cita(sala=sala_101, fecha_hora=...)

# ✅ Válido: 2 horas después (12:00)
cita2 = cita_manager.programar_cita(
    sala=sala_101,
    fecha_hora=datetime(2025, 10, 1, 12, 0),
    ...
)

# ❌ Inválido: 1.5 horas después (11:30)
# Lanza: CitaException("La sala no está disponible en ese horario...")
```

#### 5. Validación de Especialidad [HU-09]

```python
# Médico: Especialidad CARDIOLOGIA
# Sala: Pertenece a Departamento de CARDIOLOGIA

# ✅ Válido: Especialidades coinciden
cita = cita_manager.programar_cita(medico=cardiologo, sala=sala_cardio, ...)

# ❌ Inválido: Especialidades no coinciden
# Medico CARDIOLOGIA con Sala de PEDIATRIA
# Lanza: CitaException("La especialidad del médico (Cardiología)
#                       no coincide con el departamento de la sala (Pediatría)")
```

### Resumen de Reglas de Negocio

| Código | Regla | Historia | Validación |
|--------|-------|----------|------------|
| RN-02.1 | Especialidad del departamento inmutable | HU-02 | Constructor |
| RN-02.2 | Médico compatible con departamento | HU-02 | agregar_medico() |
| RN-02.3 | Departamento debe tener ≥1 sala | HU-02 | Manual |
| RN-06.1 | Sala pertenece a un solo departamento | HU-06 | set_departamento() |
| RN-06.2 | Número de sala inmutable | HU-06 | Config.frozen |
| RN-07.1 | Cita en fecha futura | HU-07 | programar_cita() |
| RN-07.2 | Costo positivo | HU-07 | programar_cita() |
| RN-08.1 | Disponibilidad médico (2h) | HU-08 | programar_cita() |
| RN-08.2 | Disponibilidad sala (2h) | HU-08 | programar_cita() |
| RN-09.1 | Especialidad médico = departamento sala | HU-09 | programar_cita() |

---

## 💾 Persistencia de Datos

### Formato CSV

El sistema guarda citas en formato CSV con la siguiente estructura:

```csv
DNI_Paciente,DNI_Medico,Numero_Sala,FechaHora,Costo,Estado,Observaciones
11111111,12345678,CARD-101,2025-10-01T10:00:00,150000.00,COMPLETADA,Paciente con antecedentes de hipertensión
22222222,23456789,PED-201,2025-10-02T14:30:00,80000.00,EN_CURSO,Control de rutina - vacunas
```

### Campos del CSV

| Campo | Tipo | Descripción | Ejemplo |
|-------|------|-------------|---------|
| DNI_Paciente | String (7-8 dígitos) | DNI del paciente | 11111111 |
| DNI_Medico | String (7-8 dígitos) | DNI del médico | 12345678 |
| Numero_Sala | String | Identificador de sala | CARD-101 |
| FechaHora | ISO 8601 | Fecha/hora de la cita | 2025-10-01T10:00:00 |
| Costo | Decimal | Costo de la consulta | 150000.00 |
| Estado | Enum | Estado de la cita | COMPLETADA |
| Observaciones | String | Notas (comas → ";") | Control de rutina |

### Características de la Persistencia

- ✅ **Formato estándar**: CSV compatible con Excel, LibreOffice, Pandas
- ✅ **Escape de caracteres**: Comas en observaciones se reemplazan por ";"
- ✅ **Codificación UTF-8**: Soporte para caracteres especiales
- ✅ **Validación en carga**: Verifica existencia de entidades referenciadas
- ✅ **Manejo de errores**: Continúa procesando líneas válidas si hay errores

### API de Persistencia

```python
# Guardar citas
cita_manager.guardar_citas("citas_hospital.csv")

# Cargar citas
citas_cargadas = cita_manager.cargar_citas(
    "citas_hospital.csv",
    pacientes_map={paciente.dni: paciente for paciente in pacientes},
    medicos_map={medico.dni: medico for medico in medicos},
    salas_map={sala.numero: sala for sala in salas}
)
```

---

## 🎨 Patrones de Diseño

### 1. Service Pattern

**Implementación**: `CitaService` (Protocol) + `CitaManager`

```python
# Interface (Protocol)
class CitaService(Protocol):
    def programar_cita(...) -> Cita: ...
    def get_citas_por_paciente(...) -> List[Cita]: ...

# Implementación
class CitaManager:
    def programar_cita(...) -> Cita:
        # Validaciones + lógica de negocio
        ...
```

**Beneficio**: Separa contrato de implementación, facilita testing y extensibilidad.

---

### 2. Strategy Pattern (Enums)

**Implementación**: `TipoSangre`, `EspecialidadMedica`, `EstadoCita`

```python
class EspecialidadMedica(Enum):
    CARDIOLOGIA = ("CARD", "Cardiología")

    def get_codigo(self) -> str:
        return self.value[0]

    def get_descripcion(self) -> str:
        return self.value[1]
```

**Beneficio**: Encapsula comportamiento específico de cada tipo sin if/else.

---

### 3. Template Method (Herencia)

**Implementación**: `Persona` → `Medico` / `Paciente`

```python
class Persona(BaseModel, ABC):
    # Atributos comunes (con validación Pydantic)
    nombre: str = Field(..., min_length=1)
    apellido: str = Field(..., min_length=1)

    @property
    def nombre_completo(self) -> str:
        return f"{self.nombre} {self.apellido}"

class Medico(Persona):
    # Atributos específicos
    matricula: Matricula
```

**Beneficio**: Reutilización de código común, estructura clara de jerarquía.

---

### 4. Manager Pattern

**Implementación**: `CitaManager` como coordinador central

```python
class CitaManager:
    def __init__(self):
        self._citas: List[Cita] = []
        self._citas_por_paciente: Dict[Paciente, List[Cita]] = {}
        self._lock = Lock()

    def programar_cita(self, ...):
        with self._lock:  # Thread-safe
            # Validaciones
            # Indexación triple
            # Relaciones bidireccionales
```

**Beneficio**: Centraliza lógica compleja, mantiene integridad de datos.

---

### Principios SOLID

| Principio | Aplicación | Ejemplo |
|-----------|------------|---------|
| **S**ingle Responsibility | Cada clase tiene una responsabilidad clara | `Cita` solo gestiona citas, `Hospital` gestiona estructura |
| **O**pen/Closed | Enums permiten agregar nuevos valores | Agregar `EspecialidadMedica.CIRUGIA` sin modificar código existente |
| **L**iskov Substitution | `Medico` y `Paciente` sustituyen a `Persona` | Funciones que reciben `Persona` funcionan con ambas subclases |
| **I**nterface Segregation | `CitaService` define solo operaciones de citas | No mezcla responsabilidades de otras entidades |
| **D**ependency Inversion | `CitaManager` depende de abstracciones | Usa `Protocol` en lugar de implementaciones concretas |

---

## 🧪 Pruebas y Validación

### Suite de Pruebas Incluida

El archivo `main.py` incluye pruebas automáticas de:

1. ✅ **Inicialización**: Hospital, departamentos, salas
2. ✅ **Registro**: Médicos y pacientes con validaciones
3. ✅ **Citas**: Programación exitosa de citas válidas
4. ✅ **Consultas**: Obtención de citas por entidad
5. ✅ **Persistencia**: Guardado y carga de CSV
6. ✅ **Validación de fecha pasada**: Debe rechazar
7. ✅ **Validación de costo negativo**: Debe rechazar
8. ✅ **Validación de especialidad**: Debe rechazar incompatibles

### Ejecutar Pruebas

```bash
# Suite de tests automatizados (pytest) — desde la raíz del repo
python -m pytest

# Demo de extremo a extremo
python -m python_hospital.main
```

### Verificación de Salida

Buscar estos indicadores:

```
[OK] Citas guardadas en citas_hospital.csv
[OK] Citas cargadas exitosamente desde archivo
[OK] Validacion fecha pasado: No se puede programar una cita en el pasado.
[OK] Validacion costo negativo: El costo debe ser mayor que cero.
[OK] Validacion especialidad incompatible: La especialidad del médico...
```

### Escribir Pruebas Personalizadas

```python
# test_sistema.py (ejemplo)
import unittest
from datetime import datetime, timedelta, date
from decimal import Decimal
from python_hospital.servicio import CitaManager, CitaException
from python_hospital.entidades import Paciente, Medico, Sala, ...

class TestCitaManager(unittest.TestCase):
    def setUp(self):
        self.cita_manager = CitaManager()
        self.paciente = Paciente(...)
        self.medico = Medico(...)
        self.sala = Sala(...)

    def test_programar_cita_exitosa(self):
        fecha = datetime.now() + timedelta(days=1)
        cita = self.cita_manager.programar_cita(
            self.paciente, self.medico, self.sala,
            fecha, Decimal("100000")
        )
        self.assertIsNotNone(cita)

    def test_rechazar_fecha_pasada(self):
        fecha = datetime.now() - timedelta(days=1)
        with self.assertRaises(CitaException):
            self.cita_manager.programar_cita(
                self.paciente, self.medico, self.sala,
                fecha, Decimal("100000")
            )

if __name__ == '__main__':
    unittest.main()
```

---

## 📈 Complejidad Computacional

| Operación | Complejidad | Explicación |
|-----------|-------------|-------------|
| `programar_cita()` | O(n + m) | n = citas médico, m = citas sala |
| `get_citas_por_paciente()` | O(1) | Índice hash directo |
| `get_citas_por_medico()` | O(1) | Índice hash directo |
| `get_citas_por_sala()` | O(1) | Índice hash directo |
| `guardar_citas()` | O(n) | n = total de citas |
| `cargar_citas()` | O(n) | n = líneas en CSV |
| `agregar_medico()` | O(1) | Operación constante |
| `agregar_paciente()` | O(1) | Operación constante |

### Optimizaciones Implementadas

1. **Triple Indexación**: Diccionarios hash para O(1) en consultas
2. **Locking Granular**: Lock solo durante operaciones críticas
3. **Lazy Loading**: Historias clínicas se generan solo cuando se necesitan
4. **Defensive Copying**: `.copy()` en lugar de generators para listas pequeñas

---

## 🗓️ Roadmap

### Versión Actual: 1.0 ✅

- [x] 12 clases de dominio + 3 enums
- [x] Servicio de citas con 5 validaciones
- [x] Persistencia CSV
- [x] Thread-safety básico
- [x] Demo completo

### Versión Futura: 2.0 🚧

- [ ] **Base de Datos**: Migración a SQLite/PostgreSQL
- [ ] **API REST**: FastAPI con endpoints CRUD
- [ ] **Testing**: Suite completa con pytest (>80% coverage)
- [ ] **CLI Interactivo**: argparse para operaciones desde terminal
- [ ] **Logging**: Sistema de auditoría completo
- [ ] **Validación Avanzada**: Pydantic para schemas
- [ ] **Async/Await**: Soporte asíncrono para I/O
- [ ] **Frontend**: Dashboard web con React
- [ ] **Autenticación**: JWT para usuarios del sistema
- [ ] **Reportes**: Generación de PDFs con reportlab

---

## 🤝 Contribución

### Cómo Contribuir

1. **Fork** el repositorio
2. **Crea una rama** para tu feature:
   ```bash
   git checkout -b feature/nueva-funcionalidad
   ```
3. **Commit** tus cambios:
   ```bash
   git commit -m "feat: agregar funcionalidad X"
   ```
4. **Push** a tu rama:
   ```bash
   git push origin feature/nueva-funcionalidad
   ```
5. **Abre un Pull Request**

### Estándares de Código

- **PEP 8**: Seguir guía de estilo de Python
- **Type Hints**: Todas las funciones deben tener anotaciones de tipo
- **Docstrings**: Documentar clases y métodos públicos
- **Testing**: Pruebas unitarias para nuevas funcionalidades

### Áreas de Contribución

- 🐛 **Reportar Bugs**: Abrir issues con reproducción clara
- 📝 **Documentación**: Mejorar README, docstrings, ejemplos
- ✨ **Nuevas Features**: Implementar funcionalidades del roadmap
- 🧪 **Testing**: Aumentar cobertura de pruebas
- 🎨 **Refactoring**: Mejoras de diseño y performance

---

## 📄 Licencia

Sistema académico para demostración de arquitectura y patrones de diseño.

**Propósito Educativo**: Este proyecto está diseñado para fines de aprendizaje y demostración de:
- Arquitectura de software limpia
- Patrones de diseño en Python
- Validaciones de reglas de negocio
- Persistencia de datos
- Principios SOLID

---

## 📞 Contacto y Soporte

### Documentación Adicional

- **`CLAUDE.md`** (root): Guía completa para desarrollo
- **`python_hospital/CLAUDE.md`**: Notas específicas de Python
- **`python_hospital/README.md`**: Documentación del paquete

### Preguntas Frecuentes

**P: ¿Qué versión de Python necesito?**
R: Python 3.8 o superior. Verifica con `python --version`.

**P: ¿Necesito instalar dependencias?**
R: Sí. El proyecto requiere **Pydantic 2.x**: `pip install -r python_hospital/requirements.txt`.

**P: ¿Cómo agrego una nueva especialidad médica?**
R: Edita `entidades/especialidad_medica.py` y agrega un nuevo valor al enum.

**P: ¿El sistema funciona con múltiples usuarios simultáneos?**
R: Sí, tiene thread-safety básico con `threading.Lock`.

**P: ¿Puedo usar una base de datos en lugar de CSV?**
R: Sí, puedes extender `CitaManager` para usar SQLAlchemy. Ver roadmap 2.0.

---

## 📊 Estadísticas del Proyecto

- **Líneas de Código**: ~3000+ (sin comentarios)
- **Archivos Python**: 19
- **Clases**: 15
- **Enums**: 3
- **Métodos**: 100+
- **Historias de Usuario**: 12 implementadas
- **Validaciones**: 10+ reglas de negocio
- **Patrones de Diseño**: 4 principales

---

## 🎓 Aprendizajes Clave

Este proyecto demuestra:

1. ✅ **Domain-Driven Design (DDD)**: Modelo rico con lógica de negocio
2. ✅ **Clean Architecture**: Separación clara de capas (dominio, servicio)
3. ✅ **SOLID Principles**: Aplicación práctica de los 5 principios
4. ✅ **Design Patterns**: Service, Strategy, Template Method, Manager
5. ✅ **Type Safety**: Type hints completos para prevenir errores
6. ✅ **Defensive Programming**: Validaciones exhaustivas, copias defensivas
7. ✅ **Concurrency**: Thread-safety con locks
8. ✅ **Data Persistence**: Serialización/deserialización CSV
9. ✅ **Error Handling**: Excepciones personalizadas con mensajes claros
10. ✅ **Code Documentation**: Docstrings, comentarios de trazabilidad

---

## 🙏 Agradecimientos

Este sistema fue desarrollado como proyecto académico para demostrar:
- Refactorización de Java a Python manteniendo arquitectura
- Aplicación de patrones de diseño en Python
- Validaciones complejas de reglas de negocio
- Buenas prácticas de desarrollo de software

---

<div align="center">

**Sistema de Gestión Hospitalaria v1.0**

Desarrollado con ❤️ en Python

[⬆ Volver arriba](#-sistema-de-gestión-hospitalaria)

</div>