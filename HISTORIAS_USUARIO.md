# 📖 Historias de Usuario - Sistema de Gestión Hospitalaria

**Proyecto**: Sistema de Gestión Hospitalaria
**Versión**: 2.0
**Fecha**: 2026
**Metodología**: Agile/Scrum

---

## 📑 Tabla de Contenidos

- [Resumen Ejecutivo](#-resumen-ejecutivo)
- [Épicas del Proyecto](#-épicas-del-proyecto)
- [Historias de Usuario](#-historias-de-usuario)
  - [Épica 1: Estructura Organizativa](#épica-1-estructura-organizativa-del-hospital)
  - [Épica 2: Gestión de Personal y Pacientes](#épica-2-gestión-de-personal-y-pacientes)
  - [Épica 3: Sistema de Citas Médicas](#épica-3-sistema-de-citas-médicas)
  - [Épica 4: Consultas y Persistencia](#épica-4-consultas-y-persistencia-de-datos)
- [Matriz de Trazabilidad](#-matriz-de-trazabilidad)
- [Glosario de Términos](#-glosario-de-términos)
- [Reglas de Negocio Globales](#-reglas-de-negocio-globales)

---

## 🎯 Resumen Ejecutivo

### Propósito del Sistema

Desarrollar un sistema integral de gestión hospitalaria que permita administrar la estructura organizativa de un hospital, gestionar el personal médico y los pacientes, programar y controlar citas médicas con validaciones complejas de reglas de negocio.

### Objetivos del Proyecto

1. ✅ **Digitalizar** la gestión de citas médicas del hospital
2. ✅ **Optimizar** la asignación de recursos (médicos, salas, horarios)
3. ✅ **Garantizar** la integridad de datos con validaciones exhaustivas
4. ✅ **Facilitar** consultas rápidas de información (O(1))
5. ✅ **Persistir** información crítica en formato interoperable (CSV)

### Alcance

- ✅ Gestión de estructura hospitalaria (hospital, departamentos, salas)
- ✅ Registro de personal médico con especialidades
- ✅ Registro de pacientes con historias clínicas
- ✅ Programación de citas con validaciones de negocio
- ✅ Consultas optimizadas por múltiples criterios
- ✅ Persistencia de datos en CSV

### Fuera de Alcance (v1.0)

- ❌ Facturación y pagos
- ❌ Gestión de inventario médico
- ❌ Integración con equipos médicos
- ❌ Sistema de turnos de personal
- ❌ Historial de cambios (auditoría completa)
- ❌ Notificaciones automáticas
- ❌ Interfaz gráfica de usuario

---

## 🗂️ Épicas del Proyecto

### Épica 1: Estructura Organizativa del Hospital
**Objetivo**: Modelar la estructura jerárquica del hospital
**Historias**: HU-01, HU-02, HU-06

### Épica 2: Gestión de Personal y Pacientes
**Objetivo**: Registrar y gestionar médicos y pacientes
**Historias**: HU-03, HU-04, HU-05

### Épica 3: Sistema de Citas Médicas
**Objetivo**: Programar citas con validaciones complejas
**Historias**: HU-07, HU-08, HU-09, HU-12

### Épica 4: Consultas y Persistencia de Datos
**Objetivo**: Consultar información y persistir datos
**Historias**: HU-10, HU-11

---

## 📋 Historias de Usuario

---

## Épica 1: Estructura Organizativa del Hospital

---

### HU-01: Gestión de Hospital

**Como** administrador del sistema
**Quiero** gestionar la información básica del hospital (nombre, dirección, teléfono)
**Para** tener una entidad central que contenga toda la estructura organizativa

#### Criterios de Aceptación

- [x] **CA-01.1**: El sistema permite crear un hospital con nombre, dirección y teléfono
- [x] **CA-01.2**: El hospital puede contener múltiples departamentos
- [x] **CA-01.3**: El hospital puede registrar múltiples pacientes
- [x] **CA-01.4**: Se pueden consultar todos los departamentos del hospital
- [x] **CA-01.5**: Se pueden consultar todos los pacientes registrados
- [x] **CA-01.6**: El sistema valida que los campos obligatorios no sean nulos ni vacíos

#### Reglas de Negocio

- **RN-01.1**: El nombre del hospital es obligatorio y no puede estar vacío
- **RN-01.2**: La dirección del hospital es obligatoria
- **RN-01.3**: El teléfono del hospital es obligatorio
- **RN-01.4**: El hospital debe tener al menos un departamento para operar
- **RN-01.5**: Las relaciones hospital-departamento y hospital-paciente son bidireccionales

#### Ejemplos de Uso

```python
# Crear hospital
hospital = Hospital(
    nombre="Hospital Central",
    direccion="Av. Libertador 1234",
    telefono="011-4567-8901"
)

# Crear y agregar departamento (relación bidireccional)
departamento = Departamento(
    nombre="Cardiología",
    especialidad=EspecialidadMedica.CARDIOLOGIA
)
hospital.agregar_departamento(departamento)

# Consultar departamentos
departamentos = hospital.get_departamentos()
print(f"Total departamentos: {len(departamentos)}")
```

#### Tareas Técnicas

- [x] Crear clase `Hospital` con atributos básicos
- [x] Implementar validaciones con Pydantic (`Field` / `@field_validator`)
- [x] Implementar método `agregar_departamento()` (con nombre único, RN-02.4)
- [x] Implementar método `agregar_paciente()` (con DNI único y hospital exclusivo)
- [x] Implementar getters que retornen copias defensivas
- [x] Implementar `esta_operativo()` (RN-01.4: requiere ≥1 departamento operativo)
- [x] Implementar `__str__` y `__repr__`

#### Clases Relacionadas

- `Hospital` (principal)
- `Departamento` (contenido)
- `Paciente` (registrado)

#### Prioridad

🔴 **ALTA** - Entidad raíz del sistema

#### Estimación

**5 Story Points**

---

### HU-02: Gestión de Departamentos

**Como** administrador del hospital
**Quiero** organizar el hospital en departamentos especializados (Cardiología, Pediatría, etc.)
**Para** agrupar médicos y salas por especialidad médica

#### Criterios de Aceptación

- [x] **CA-02.1**: Cada departamento tiene un nombre y una especialidad médica
- [x] **CA-02.2**: La especialidad del departamento es inmutable (no se puede cambiar)
- [x] **CA-02.3**: Solo se pueden asignar médicos con especialidad compatible
- [x] **CA-02.4**: Un departamento puede tener múltiples salas
- [x] **CA-02.5**: Un departamento puede tener múltiples médicos
- [x] **CA-02.6**: Se puede crear una sala directamente desde el departamento
- [x] **CA-02.7**: El sistema rechaza agregar médicos con especialidad diferente

#### Reglas de Negocio

- **RN-02.1**: La especialidad del departamento es inmutable después de la creación
- **RN-02.2**: Solo se pueden asignar médicos cuya especialidad coincida con la del departamento
- **RN-02.3**: Un departamento debe tener al menos una sala para funcionar
- **RN-02.4**: El nombre del departamento debe ser único dentro del hospital
- **RN-02.5**: Las relaciones departamento-médico y departamento-sala son bidireccionales

#### Ejemplos de Uso

```python
# Crear departamento
departamento = Departamento(
    nombre="Cardiología",
    especialidad=EspecialidadMedica.CARDIOLOGIA
)

# Crear salas en el departamento
sala_101 = departamento.crear_sala("CARD-101", "Consultorio")
sala_102 = departamento.crear_sala("CARD-102", "Quirófano")

# Agregar médico con especialidad compatible
medico_cardiologo = Medico(..., especialidad=EspecialidadMedica.CARDIOLOGIA)
departamento.agregar_medico(medico_cardiologo)  # ✅ OK

# Intentar agregar médico con especialidad incompatible
medico_pediatra = Medico(..., especialidad=EspecialidadMedica.PEDIATRIA)
departamento.agregar_medico(medico_pediatra)  # ❌ ValueError
```

#### Tareas Técnicas

- [x] Crear clase `Departamento` con Pydantic `BaseModel`
- [x] Hacer la `especialidad` inmutable con `Field(frozen=True)` (RN-02.1)
- [x] Implementar `agregar_medico()` con validación de especialidad, DNI único (RN-03.1) y departamento exclusivo (RN-03.4)
- [x] Implementar método `crear_sala()`
- [x] Implementar método `agregar_sala()`
- [x] Validar que no se repitan números de sala
- [x] Implementar `esta_operativo()` (RN-02.3: requiere ≥1 sala)
- [x] Implementar getters con copias defensivas

#### Clases Relacionadas

- `Departamento` (principal)
- `Hospital` (contenedor)
- `Medico` (asignado)
- `Sala` (contenida)
- `EspecialidadMedica` (enum)

#### Prioridad

🔴 **ALTA** - Estructura fundamental del sistema

#### Estimación

**8 Story Points**

---

### HU-06: Gestión de Salas

**Como** administrador del hospital
**Quiero** gestionar las salas físicas del hospital (consultorios, quirófanos, emergencias)
**Para** asignarlas a departamentos y programar citas en ellas

#### Criterios de Aceptación

- [x] **CA-06.1**: Cada sala tiene un número identificador único y un tipo
- [x] **CA-06.2**: Una sala pertenece exclusivamente a un departamento
- [x] **CA-06.3**: El número de sala es inmutable
- [x] **CA-06.4**: El tipo de sala es descriptivo (no afecta funcionalidad)
- [x] **CA-06.5**: Se pueden consultar las citas programadas en una sala
- [x] **CA-06.6**: El sistema valida que el número de sala no esté vacío

#### Reglas de Negocio

- **RN-06.1**: La sala pertenece exclusivamente a un departamento (no puede cambiar)
- **RN-06.2**: El número de sala es inmutable después de la creación
- **RN-06.3**: El tipo de sala es descriptivo y no afecta la funcionalidad del sistema
- **RN-06.4**: Una sala puede tener múltiples citas programadas (en horarios diferentes)
- **RN-06.5**: Dos salas pueden tener el mismo tipo pero no el mismo número

#### Ejemplos de Uso

```python
# Crear sala
sala = Sala(
    numero="CARD-101",
    tipo="Consultorio"
)

# Asignar a departamento
departamento.agregar_sala(sala)

# Consultar sala
print(sala.numero)  # CARD-101
print(sala.tipo)    # Consultorio
print(sala.get_departamento().nombre)  # Cardiología

# Obtener citas de la sala
citas_sala = sala.get_citas()
```

#### Tareas Técnicas

- [x] Crear clase `Sala` con Pydantic `BaseModel`
- [x] Implementar validaciones con `@field_validator`
- [x] Implementar método `set_departamento()` (bidireccional)
- [x] Implementar método `add_cita()`
- [x] Implementar método `get_citas()` con copia defensiva
- [x] Implementar `__str__` y `__repr__`
- [x] Implementar `__hash__` y `__eq__` personalizados

#### Clases Relacionadas

- `Sala` (principal)
- `Departamento` (contenedor)
- `Cita` (programada en sala)

#### Prioridad

🟡 **MEDIA** - Necesaria para programar citas

#### Estimación

**3 Story Points**

---

## Épica 2: Gestión de Personal y Pacientes

---

### HU-03: Registro de Médicos

**Como** administrador de personal
**Quiero** registrar médicos con sus datos personales, matrícula profesional y especialidad
**Para** asignarlos a departamentos y poder programar citas con ellos

#### Criterios de Aceptación

- [x] **CA-03.1**: Se pueden registrar médicos con nombre, apellido, DNI, fecha de nacimiento y tipo de sangre
- [x] **CA-03.2**: Cada médico tiene una matrícula profesional única (formato MP-NNNNNN)
- [x] **CA-03.3**: Cada médico tiene una especialidad médica
- [x] **CA-03.4**: El DNI del médico debe tener 7-8 dígitos
- [x] **CA-03.5**: La matrícula debe seguir el formato MP- seguido de 4-6 dígitos
- [x] **CA-03.6**: Se puede consultar el nombre completo del médico
- [x] **CA-03.7**: Se puede calcular la edad del médico automáticamente
- [x] **CA-03.8**: El sistema valida que todos los campos obligatorios estén completos

#### Reglas de Negocio

- **RN-03.1**: El DNI debe ser único en el sistema (7-8 dígitos numéricos)
- **RN-03.2**: La matrícula profesional debe seguir el formato `MP-\d{4,6}`
- **RN-03.3**: La especialidad del médico debe coincidir con el departamento al que se asigna
- **RN-03.4**: Un médico solo puede pertenecer a un departamento a la vez
- **RN-03.5**: La matrícula profesional es inmutable
- **RN-03.6**: El médico hereda validaciones de la clase Persona

#### Ejemplos de Uso

```python
from datetime import date

# Crear médico
medico = Medico(
    nombre="Carlos",
    apellido="González",
    dni="12345678",
    fecha_nacimiento=date(1975, 3, 20),
    tipo_sangre=TipoSangre.O_POSITIVO,
    matricula=Matricula(numero="MP-12345"),
    especialidad=EspecialidadMedica.CARDIOLOGIA
)

# Consultar información
print(medico.nombre_completo)  # Carlos González
print(medico.edad)  # 50 (calculado automáticamente)
print(medico.matricula.numero)  # MP-12345
print(medico.especialidad.get_descripcion())  # Cardiología

# Asignar a departamento
departamento_cardio.agregar_medico(medico)
```

#### Validaciones Implementadas

```python
# ✅ DNI válido: 7-8 dígitos
medico = Medico(dni="12345678", ...)  # OK

# ❌ DNI inválido: menos de 7 dígitos
medico = Medico(dni="123", ...)  # ValueError

# ✅ Matrícula válida
matricula = Matricula(numero="MP-12345")  # OK

# ❌ Matrícula inválida
matricula = Matricula(numero="M-123")  # ValueError
```

#### Tareas Técnicas

- [x] Crear clase abstracta `Persona` con Pydantic + ABC
- [x] Crear clase `Medico` que hereda de `Persona`
- [x] Crear clase `Matricula` con Pydantic y `@field_validator`
- [x] Implementar propiedad `nombre_completo`
- [x] Implementar propiedad `edad` (calculada)
- [x] Implementar validación de DNI con `Field(pattern=...)`
- [x] Implementar validación de matrícula con `@field_validator`
- [x] Implementar `__hash__` y `__eq__` personalizados
- [x] Implementar método `set_departamento()` (bidireccional)

#### Clases Relacionadas

- `Persona` (clase base abstracta)
- `Medico` (principal)
- `Matricula` (value object)
- `EspecialidadMedica` (enum)
- `TipoSangre` (enum)
- `Departamento` (contenedor)

#### Prioridad

🔴 **ALTA** - Fundamental para el sistema de citas

#### Estimación

**8 Story Points**

---

### HU-04: Registro de Pacientes

**Como** recepcionista del hospital
**Quiero** registrar pacientes con sus datos personales y de contacto
**Para** poder programar citas médicas para ellos

#### Criterios de Aceptación

- [x] **CA-04.1**: Se pueden registrar pacientes con nombre, apellido, DNI, fecha de nacimiento y tipo de sangre
- [x] **CA-04.2**: Cada paciente tiene teléfono y dirección **obligatorios** (`Field(..., min_length=1)`)
- [x] **CA-04.3**: El DNI del paciente debe tener 7-8 dígitos
- [x] **CA-04.4**: Se puede consultar el nombre completo del paciente
- [x] **CA-04.5**: Se puede calcular la edad del paciente automáticamente
- [x] **CA-04.6**: Al crear un paciente se genera automáticamente su historia clínica
- [x] **CA-04.7**: El sistema valida que los campos obligatorios no estén vacíos

#### Reglas de Negocio

- **RN-04.1**: El DNI debe ser único en el sistema (7-8 dígitos numéricos)
- **RN-04.2**: El teléfono y la dirección son obligatorios y no pueden estar vacíos
- **RN-04.3**: Un paciente solo puede estar registrado en un hospital a la vez
- **RN-04.4**: La historia clínica se auto-genera con formato HC-{DNI}-{AÑO}
- **RN-04.5**: El paciente hereda validaciones de la clase Persona

#### Ejemplos de Uso

```python
from datetime import date

# Crear paciente
paciente = Paciente(
    nombre="María",
    apellido="López",
    dni="11111111",
    fecha_nacimiento=date(1985, 5, 15),
    tipo_sangre=TipoSangre.A_POSITIVO,
    telefono="011-1111-1111",
    direccion="Calle Falsa 123"
)

# Consultar información
print(paciente.nombre_completo)  # María López
print(paciente.edad)  # 39 (calculado)
print(paciente.tipo_sangre.get_descripcion())  # A Positivo

# Historia clínica auto-generada
print(paciente.historia_clinica.numero_historia)  # HC-11111111-2025

# Registrar en hospital
hospital.agregar_paciente(paciente)
```

#### Tareas Técnicas

- [x] Crear clase `Paciente` que hereda de `Persona`
- [x] Implementar auto-generación de historia clínica con `@model_validator`
- [x] Implementar `__hash__` y `__eq__` personalizados
- [x] Implementar validaciones heredadas de Persona con Pydantic
- [x] Implementar método `set_hospital()` (bidireccional)
- [x] Implementar lista de citas del paciente

#### Clases Relacionadas

- `Persona` (clase base abstracta)
- `Paciente` (principal)
- `HistoriaClinica` (auto-generada)
- `TipoSangre` (enum)
- `Hospital` (contenedor)
- `Cita` (programada para el paciente)

#### Prioridad

🔴 **ALTA** - Fundamental para el sistema de citas

#### Estimación

**5 Story Points**

---

### HU-05: Historia Clínica

**Como** médico
**Quiero** que cada paciente tenga una historia clínica para registrar diagnósticos, tratamientos y alergias
**Para** tener un registro completo del historial médico del paciente

#### Criterios de Aceptación

- [x] **CA-05.1**: Cada paciente tiene una historia clínica única
- [x] **CA-05.2**: La historia clínica se genera automáticamente con formato HC-{DNI}-{AÑO}
- [x] **CA-05.3**: Se pueden agregar diagnósticos a la historia clínica
- [x] **CA-05.4**: Se pueden agregar tratamientos a la historia clínica
- [x] **CA-05.5**: Se pueden agregar alergias a la historia clínica
- [x] **CA-05.6**: El número de historia clínica es inmutable
- [x] **CA-05.7**: Se puede consultar la lista completa de diagnósticos, tratamientos y alergias

#### Reglas de Negocio

- **RN-05.1**: El número de historia clínica sigue el formato `HC-{DNI}-{AÑO}`
- **RN-05.2**: El número de historia clínica es inmutable después de la creación
- **RN-05.3**: Una historia clínica pertenece exclusivamente a un paciente
- **RN-05.4**: Los diagnósticos, tratamientos y alergias son listas que pueden crecer
- **RN-05.5**: La fecha de creación se registra automáticamente

#### Ejemplos de Uso

```python
# La historia se auto-genera al crear el paciente
paciente = Paciente(
    nombre="María",
    dni="11111111",
    ...
)

# Acceder a la historia clínica
historia = paciente.historia_clinica
print(historia.numero_historia)  # HC-11111111-2025
print(historia.fecha_creacion)    # 2025-09-30

# Agregar información médica
historia.agregar_diagnostico("Hipertensión arterial")
historia.agregar_diagnostico("Diabetes tipo 2")

historia.agregar_tratamiento("Enalapril 10mg")
historia.agregar_tratamiento("Metformina 850mg")

historia.agregar_alergia("Penicilina")
historia.agregar_alergia("Ibuprofeno")

# Consultar información
print(historia.get_diagnosticos())  # ['Hipertensión arterial', 'Diabetes tipo 2']
print(historia.get_tratamientos())  # ['Enalapril 10mg', 'Metformina 850mg']
print(historia.get_alergias())      # ['Penicilina', 'Ibuprofeno']
```

#### Tareas Técnicas

- [x] Crear clase `HistoriaClinica` con Pydantic `BaseModel`
- [x] Implementar auto-generación de número con validación
- [x] Implementar listas mutables para diagnósticos, tratamientos, alergias
- [x] Implementar métodos `agregar_diagnostico()`, `agregar_tratamiento()`, `agregar_alergia()`
- [x] Implementar getters con copias defensivas
- [x] Integrar creación automática en `Paciente` con `@model_validator`

#### Clases Relacionadas

- `HistoriaClinica` (principal)
- `Paciente` (propietario)

#### Prioridad

🟡 **MEDIA** - Mejora la gestión médica

#### Estimación

**3 Story Points**

---

## Épica 3: Sistema de Citas Médicas

---

### HU-07: Programación de Citas

**Como** recepcionista
**Quiero** programar citas médicas vinculando paciente, médico, sala, fecha/hora y costo
**Para** coordinar las consultas médicas del hospital

#### Criterios de Aceptación

- [x] **CA-07.1**: Se pueden programar citas especificando paciente, médico, sala, fecha/hora y costo
- [x] **CA-07.2**: La fecha/hora de la cita debe ser en el futuro
- [x] **CA-07.3**: El costo de la cita debe ser positivo (mayor que cero)
- [x] **CA-07.4**: Se pueden agregar observaciones opcionales a la cita
- [x] **CA-07.5**: La cita se crea con estado inicial PROGRAMADA
- [x] **CA-07.6**: El sistema rechaza citas con fecha pasada
- [x] **CA-07.7**: El sistema rechaza citas con costo negativo o cero

#### Reglas de Negocio

- **RN-07.1**: La fecha/hora debe ser estrictamente en el futuro (no se permiten citas en el pasado)
- **RN-07.2**: El costo debe ser mayor que cero (tipo Decimal para precisión)
- **RN-07.3**: El estado inicial de toda cita es PROGRAMADA
- **RN-07.4**: Las observaciones son opcionales pero pueden contener información relevante
- **RN-07.5**: Una cita vincula exactamente un paciente, un médico y una sala

#### Ejemplos de Uso

```python
from datetime import datetime, timedelta
from decimal import Decimal

# Programar cita válida ✅
cita = cita_manager.programar_cita(
    paciente=paciente,
    medico=medico,
    sala=sala,
    fecha_hora=datetime.now() + timedelta(days=1),  # Mañana
    costo=Decimal("150000.00"),
    observaciones="Paciente con antecedentes de hipertensión"
)
print(f"Cita programada: {cita.estado.get_descripcion()}")

# Intentar programar cita en el pasado ❌
try:
    cita_invalida = cita_manager.programar_cita(
        ...,
        fecha_hora=datetime.now() - timedelta(days=1),  # Ayer
        ...
    )
except CitaException as e:
    print(f"Error: {e}")  # "No se puede programar una cita en el pasado"

# Intentar programar cita con costo negativo ❌
try:
    cita_invalida = cita_manager.programar_cita(
        ...,
        costo=Decimal("-100.00"),
        ...
    )
except CitaException as e:
    print(f"Error: {e}")  # "El costo debe ser mayor que cero"
```

#### Validaciones Implementadas

| Validación | Condición | Excepción |
|------------|-----------|-----------|
| Fecha futura | `fecha_hora > datetime.now()` | CitaException |
| Costo positivo | `costo > 0` | CitaException |
| Paciente no nulo | `paciente is not None` | ValueError |
| Médico no nulo | `medico is not None` | ValueError |
| Sala no nula | `sala is not None` | ValueError |

#### Tareas Técnicas

- [x] Crear clase `Cita` con Pydantic `BaseModel`
- [x] Crear enum `EstadoCita` con 5 estados (compatibles con Pydantic)
- [x] Crear excepción personalizada `CitaException`
- [x] Implementar validación de fecha futura en `CitaManager`
- [x] Implementar validación de costo positivo con `Field(..., gt=0)`
- [x] Implementar método `set_estado()`
- [x] Implementar método `to_csv_string()` para serialización

#### Clases Relacionadas

- `Cita` (principal)
- `CitaManager` (servicio)
- `CitaException` (excepción)
- `EstadoCita` (enum)
- `Paciente`, `Medico`, `Sala` (entidades vinculadas)

#### Prioridad

🔴 **CRÍTICA** - Funcionalidad core del sistema

#### Estimación

**8 Story Points**

---

### HU-08: Validación de Disponibilidad

**Como** recepcionista
**Quiero** que el sistema valide automáticamente la disponibilidad de médicos y salas
**Para** evitar conflictos de horarios y dobles reservas

#### Criterios de Aceptación

- [x] **CA-08.1**: El sistema verifica que el médico no tenga otra cita en las 2 horas previas o posteriores
- [x] **CA-08.2**: El sistema verifica que la sala no esté ocupada en las 2 horas previas o posteriores
- [x] **CA-08.3**: El sistema rechaza citas si el médico no está disponible
- [x] **CA-08.4**: El sistema rechaza citas si la sala no está disponible
- [x] **CA-08.5**: El mensaje de error indica claramente el motivo del rechazo
- [x] **CA-08.6**: La validación se realiza automáticamente al programar la cita

#### Reglas de Negocio

- **RN-08.1**: Debe haber al menos 2 horas de diferencia entre citas del mismo médico
- **RN-08.2**: Debe haber al menos 2 horas de diferencia entre citas en la misma sala
- **RN-08.3**: La validación usa valor absoluto de la diferencia de tiempo
- **RN-08.4**: Se considera la diferencia en segundos y se convierte a horas
- **RN-08.5**: Si hay conflicto, la cita no se programa y se lanza excepción

#### Ejemplos de Uso

```python
from datetime import datetime, timedelta

# Programar primera cita ✅
cita1 = cita_manager.programar_cita(
    medico=doctor,
    sala=sala_101,
    fecha_hora=datetime(2025, 10, 1, 10, 0),  # 10:00
    ...
)

# Intentar programar cita muy cercana con mismo médico ❌
try:
    cita2 = cita_manager.programar_cita(
        medico=doctor,  # Mismo médico
        sala=sala_102,
        fecha_hora=datetime(2025, 10, 1, 11, 0),  # 11:00 (solo 1 hora después)
        ...
    )
except CitaException as e:
    print(e)  # "El médico no está disponible en ese horario..."

# Programar cita con 2+ horas de diferencia ✅
cita3 = cita_manager.programar_cita(
    medico=doctor,
    sala=sala_102,
    fecha_hora=datetime(2025, 10, 1, 14, 0),  # 14:00 (4 horas después)
    ...
)  # OK

# Intentar programar en sala ocupada ❌
try:
    cita4 = cita_manager.programar_cita(
        medico=otro_doctor,
        sala=sala_101,  # Misma sala que cita1
        fecha_hora=datetime(2025, 10, 1, 11, 30),  # 11:30 (1.5 horas después)
        ...
    )
except CitaException as e:
    print(e)  # "La sala no está disponible en ese horario..."
```

#### Algoritmo de Validación

```python
def _es_medico_disponible(self, medico, fecha_hora):
    """
    Devuelve True si no hay citas del médico dentro de 2 horas.
    (programar_cita() lanza CitaException cuando esto retorna False.)
    """
    for cita_existente in self.citas_por_medico.get(medico, []):
        horas = abs((cita_existente.fecha_hora - fecha_hora).total_seconds()) / 3600
        if horas < 2:
            return False
    return True
```

#### Tareas Técnicas

- [x] Implementar método `_es_medico_disponible()` en CitaManager
- [x] Implementar método `_es_sala_disponible()` en CitaManager
- [x] Usar `abs()` y `total_seconds()` para cálculo de diferencia
- [x] Integrar validaciones en `programar_cita()`
- [x] Crear mensajes de error descriptivos

#### Clases Relacionadas

- `CitaManager` (implementa validaciones)
- `Cita` (entidad validada)
- `Medico` (disponibilidad validada)
- `Sala` (disponibilidad validada)

#### Prioridad

🔴 **CRÍTICA** - Evita conflictos de horarios

#### Estimación

**13 Story Points** (complejidad alta)

---

### HU-09: Validación de Especialidades

**Como** administrador del sistema
**Quiero** que el sistema valide que la especialidad del médico coincida con el departamento de la sala
**Para** garantizar que las consultas se realicen en el contexto apropiado

#### Criterios de Aceptación

- [x] **CA-09.1**: El sistema verifica que el médico y la sala tengan especialidades compatibles
- [x] **CA-09.2**: Se rechaza la cita si la especialidad del médico no coincide con el departamento de la sala
- [x] **CA-09.3**: El mensaje de error indica las especialidades en conflicto
- [x] **CA-09.4**: La validación se realiza automáticamente al programar la cita

#### Reglas de Negocio

- **RN-09.1**: La especialidad del médico debe ser igual a la especialidad del departamento al que pertenece la sala
- **RN-09.2**: Cardiólogo solo puede atender en salas del departamento de Cardiología
- **RN-09.3**: Pediatra solo puede atender en salas del departamento de Pediatría
- **RN-09.4**: Esta regla aplica para todas las especialidades sin excepción

#### Ejemplos de Uso

```python
# Crear entidades
medico_cardiologo = Medico(
    ...,
    especialidad=EspecialidadMedica.CARDIOLOGIA
)

depto_cardio = Departamento(
    nombre="Cardiología",
    especialidad=EspecialidadMedica.CARDIOLOGIA
)
sala_cardio = depto_cardio.crear_sala("CARD-101", "Consultorio")

depto_pediatria = Departamento(
    nombre="Pediatría",
    especialidad=EspecialidadMedica.PEDIATRIA
)
sala_pediatria = depto_pediatria.crear_sala("PED-201", "Consultorio")

# Cita válida: Cardiólogo en sala de Cardiología ✅
cita_valida = cita_manager.programar_cita(
    medico=medico_cardiologo,
    sala=sala_cardio,  # Especialidad coincide
    ...
)

# Cita inválida: Cardiólogo en sala de Pediatría ❌
try:
    cita_invalida = cita_manager.programar_cita(
        medico=medico_cardiologo,
        sala=sala_pediatria,  # Especialidad NO coincide
        ...
    )
except CitaException as e:
    print(e)
    # "La especialidad del médico (Cardiología) no coincide
    #  con el departamento de la sala (Pediatría)"
```

#### Algoritmo de Validación

```python
def validar_especialidad(medico, sala):
    """
    Verifica que la especialidad del médico coincida
    con el departamento de la sala.
    """
    especialidad_medico = medico.especialidad
    especialidad_departamento = sala.get_departamento().especialidad

    if especialidad_medico != especialidad_departamento:
        raise CitaException(
            f"La especialidad del médico ({especialidad_medico.get_descripcion()}) "
            f"no coincide con el departamento de la sala "
            f"({especialidad_departamento.get_descripcion()})"
        )
```

#### Tareas Técnicas

- [x] Validar la compatibilidad de especialidad en línea dentro de `programar_cita()`
- [x] Comparar enums de especialidad correctamente (`medico.especialidad != sala.get_departamento().especialidad`)
- [x] Crear mensaje de error descriptivo con nombres de especialidades

#### Clases Relacionadas

- `CitaManager` (implementa validación)
- `Medico` (tiene especialidad)
- `Sala` (pertenece a departamento con especialidad)
- `Departamento` (tiene especialidad)
- `EspecialidadMedica` (enum comparado)

#### Prioridad

🟡 **ALTA** - Garantiza coherencia del sistema

#### Estimación

**5 Story Points**

---

### HU-12: Gestión de Estados de Cita

**Como** personal médico
**Quiero** gestionar el estado de las citas (programada, en curso, completada, cancelada, no asistió)
**Para** llevar un seguimiento del ciclo de vida de cada cita

#### Criterios de Aceptación

- [x] **CA-12.1**: Una cita puede estar en uno de 5 estados: PROGRAMADA, EN_CURSO, COMPLETADA, CANCELADA, NO_ASISTIO
- [x] **CA-12.2**: El estado inicial de toda cita es PROGRAMADA
- [x] **CA-12.3**: Se puede cambiar el estado de una cita mediante el método `set_estado()`
- [x] **CA-12.4**: Cada estado tiene una descripción legible
- [x] **CA-12.5**: El estado se persiste correctamente en el CSV

#### Reglas de Negocio

- **RN-12.1**: Toda cita nueva tiene estado PROGRAMADA por defecto
- **RN-12.2**: Los estados posibles son:
  - **PROGRAMADA**: Cita confirmada y pendiente
  - **EN_CURSO**: Cita actualmente en progreso
  - **COMPLETADA**: Cita finalizada exitosamente
  - **CANCELADA**: Cita cancelada por paciente o médico
  - **NO_ASISTIO**: Paciente no asistió a la cita
- **RN-12.3**: No hay restricciones de transición entre estados (sistema simple)

#### Ejemplos de Uso

```python
# Crear cita (estado inicial: PROGRAMADA)
cita = cita_manager.programar_cita(...)
print(cita.estado)  # EstadoCita.PROGRAMADA
print(cita.estado.get_descripcion())  # "Cita programada y confirmada"

# Cuando el paciente llega
cita.set_estado(EstadoCita.EN_CURSO)
print(cita.estado.get_descripcion())  # "Cita en curso"

# Cuando termina la consulta
cita.set_estado(EstadoCita.COMPLETADA)
print(cita.estado.get_descripcion())  # "Cita completada exitosamente"

# Si el paciente cancela
cita.set_estado(EstadoCita.CANCELADA)
print(cita.estado.get_descripcion())  # "Cita cancelada"

# Si no asiste
cita.set_estado(EstadoCita.NO_ASISTIO)
print(cita.estado.get_descripcion())  # "Paciente no asistió"
```

#### Estados Disponibles

| Estado | Descripción | Uso |
|--------|-------------|-----|
| `PROGRAMADA` | Cita programada y confirmada | Estado inicial |
| `EN_CURSO` | Cita en curso | Paciente siendo atendido |
| `COMPLETADA` | Cita completada exitosamente | Consulta finalizada |
| `CANCELADA` | Cita cancelada | Cancelación anticipada |
| `NO_ASISTIO` | Paciente no asistió | Ausencia del paciente |

#### Tareas Técnicas

- [x] Crear enum `EstadoCita` con 5 valores
- [x] Implementar método `get_descripcion()` en cada estado
- [x] Implementar método `set_estado()` en clase Cita
- [x] Integrar estado en serialización CSV
- [x] Integrar estado en deserialización CSV

#### Clases Relacionadas

- `EstadoCita` (enum principal)
- `Cita` (tiene estado)
- `CitaManager` (gestiona citas con estados)

#### Prioridad

🟡 **MEDIA** - Mejora el seguimiento de citas

#### Estimación

**3 Story Points**

---

## Épica 4: Consultas y Persistencia de Datos

---

### HU-10: Consulta de Citas

**Como** usuario del sistema
**Quiero** consultar citas por paciente, médico o sala de forma eficiente
**Para** obtener información rápidamente sin recorrer todas las citas

#### Criterios de Aceptación

- [x] **CA-10.1**: Se pueden consultar todas las citas de un paciente específico
- [x] **CA-10.2**: Se pueden consultar todas las citas de un médico específico
- [x] **CA-10.3**: Se pueden consultar todas las citas en una sala específica
- [x] **CA-10.4**: Las consultas son eficientes (complejidad O(1))
- [x] **CA-10.5**: Se puede obtener la lista completa de todas las citas del sistema
- [x] **CA-10.6**: Las listas retornadas son copias (no modificables externamente)

#### Reglas de Negocio

- **RN-10.1**: Las consultas usan índices hash para obtener resultados en O(1)
- **RN-10.2**: El sistema mantiene tres índices: por paciente, por médico, por sala
- **RN-10.3**: Las listas retornadas son copias defensivas (inmutables)
- **RN-10.4**: Si no hay citas para una entidad, se retorna lista vacía
- **RN-10.5**: Los índices se actualizan automáticamente al programar citas

#### Ejemplos de Uso

```python
# Obtener citas de un paciente (O(1))
citas_maria = cita_manager.get_citas_por_paciente(paciente)
print(f"María tiene {len(citas_maria)} citas")
for cita in citas_maria:
    print(f"  - {cita.fecha_hora} con Dr. {cita.medico.apellido}")

# Obtener citas de un médico (O(1))
citas_doctor = cita_manager.get_citas_por_medico(medico)
print(f"Dr. González tiene {len(citas_doctor)} citas programadas")

# Obtener citas de una sala (O(1))
citas_sala = cita_manager.get_citas_por_sala(sala)
print(f"Sala CARD-101: {len(citas_sala)} citas")

# Todas las citas del sistema (no hay método dedicado: atributo público .citas)
todas_las_citas = cita_manager.citas
print(f"Total de citas en el sistema: {len(todas_las_citas)}")

# Las listas de get_citas_por_* son copias (inmutables)
citas_copia = cita_manager.get_citas_por_paciente(paciente)
citas_copia.append(None)  # No afecta al sistema interno
```

#### Estructura de Índices

```python
class CitaManager:
    def __init__(self):
        self.citas: List[Cita] = []
        self.citas_por_paciente: Dict[Paciente, List[Cita]] = {}
        self.citas_por_medico: Dict[Medico, List[Cita]] = {}
        self.citas_por_sala: Dict[Sala, List[Cita]] = {}
        self._lock = Lock()
```

#### Complejidad Computacional

| Operación | Complejidad | Explicación |
|-----------|-------------|-------------|
| `get_citas_por_paciente()` | O(1) | Lookup O(1) en el índice; la copia defensiva añade O(k) |
| `get_citas_por_medico()` | O(1) | Lookup O(1) en el índice; la copia defensiva añade O(k) |
| `get_citas_por_sala()` | O(1) | Lookup O(1) en el índice; la copia defensiva añade O(k) |
| `.citas` (atributo) | O(1) | Lista pública con todas las citas |

#### Tareas Técnicas

- [x] Crear tres diccionarios de índices en CitaManager
- [x] Implementar método `get_citas_por_paciente()`
- [x] Implementar método `get_citas_por_medico()`
- [x] Implementar método `get_citas_por_sala()`
- [x] Exponer todas las citas vía el atributo `.citas`
- [x] Retornar copias con `.copy()` en los métodos `get_citas_por_*`
- [x] Actualizar índices en `programar_cita()`

#### Clases Relacionadas

- `CitaManager` (implementa consultas)
- `Cita` (entidad consultada)
- `Paciente`, `Medico`, `Sala` (llaves de índices)

#### Prioridad

🔴 **ALTA** - Funcionalidad core del sistema

#### Estimación

**8 Story Points**

---

### HU-11: Persistencia de Datos

**Como** administrador del sistema
**Quiero** guardar y cargar citas desde archivos CSV
**Para** persistir la información entre sesiones y permitir interoperabilidad

#### Criterios de Aceptación

- [x] **CA-11.1**: Las citas se pueden guardar en formato CSV
- [x] **CA-11.2**: Las citas se pueden cargar desde un archivo CSV
- [x] **CA-11.3**: El formato CSV incluye: DNI paciente, DNI médico, número sala, fecha/hora, costo, estado, observaciones
- [x] **CA-11.4**: Las comas en observaciones se escapan (reemplazan por ";")
- [x] **CA-11.5**: La fecha/hora se serializa en formato ISO 8601
- [x] **CA-11.6**: El costo se serializa con 2 decimales
- [x] **CA-11.7**: Se valida que las entidades referenciadas existan al cargar

#### Reglas de Negocio

- **RN-11.1**: El formato CSV es: `DNI_Paciente,DNI_Medico,Numero_Sala,FechaHora,Costo,Estado,Observaciones`
- **RN-11.2**: La codificación del archivo es UTF-8
- **RN-11.3**: Las comas en observaciones se reemplazan por ";" para evitar conflictos
- **RN-11.4**: Las fechas usan formato ISO 8601 (YYYY-MM-DDTHH:MM:SS)
- **RN-11.5**: Al cargar, se requieren mapeos de pacientes, médicos y salas por DNI/número
- **RN-11.6**: Si una entidad referenciada no existe, se aborta la carga lanzando `CitaException` (se imprime la línea problemática antes de relanzar)

#### Ejemplos de Uso

```python
# Guardar citas a CSV
try:
    cita_manager.guardar_citas("citas_hospital.csv")
    print("✅ Citas guardadas exitosamente")
except Exception as e:
    print(f"❌ Error al guardar: {e}")

# Cargar citas desde CSV
# Primero crear mapeos de entidades
pacientes_map = {p.dni: p for p in hospital.get_pacientes()}
medicos_map = {}
salas_map = {}

for depto in hospital.get_departamentos():
    for medico in depto.get_medicos():
        medicos_map[medico.dni] = medico
    for sala in depto.get_salas():
        salas_map[sala.numero] = sala

# Cargar citas — cargar_citas() NO retorna; actualiza el estado del manager.
try:
    cita_manager.cargar_citas(
        "citas_hospital.csv",
        pacientes_map,
        medicos_map,
        salas_map
    )
    print(f"✅ Se cargaron {len(cita_manager.citas)} citas")
except CitaException as e:
    print(f"❌ Error al cargar: {e}")
```

#### Formato CSV

**Ejemplo de archivo `citas_hospital.csv`:**

```csv
11111111,12345678,CARD-101,2025-10-01T10:00:00,150000.00,COMPLETADA,Paciente con antecedentes de hipertensión
22222222,23456789,PED-201,2025-10-02T14:30:00,80000.00,EN_CURSO,Control de rutina - vacunas
33333333,34567890,TRAUMA-301,2025-10-03T09:15:00,120000.00,PROGRAMADA,Seguimiento post-fractura
```

#### Serialización

```python
def to_csv_string(self) -> str:
    """Serializa la cita a formato CSV."""
    observaciones_escapadas = self.observaciones.replace(",", ";")
    return (
        f"{self.paciente.dni},"
        f"{self.medico.dni},"
        f"{self.sala.numero},"
        f"{self.fecha_hora.isoformat()},"
        f"{str(self.costo)},"
        f"{self.estado.name},"
        f"{observaciones_escapadas}"
    )
```

#### Tareas Técnicas

- [x] Implementar método `to_csv_string()` en clase Cita
- [x] Implementar método `guardar_citas()` en CitaManager
- [x] Implementar método `cargar_citas()` en CitaManager
- [x] Usar `with open()` para manejo seguro de archivos
- [x] Usar codificación UTF-8
- [x] Escapar comas en observaciones
- [x] Parsear fechas ISO 8601 con `datetime.fromisoformat()`
- [x] Parsear Decimal para costos
- [x] Validar existencia de entidades al cargar

#### Clases Relacionadas

- `Cita` (implementa serialización)
- `CitaManager` (implementa guardado/carga)
- `Paciente`, `Medico`, `Sala` (entidades referenciadas)
- `EstadoCita` (serializado como nombre)

#### Prioridad

🟡 **MEDIA** - Necesaria para persistencia

#### Estimación

**8 Story Points**

---

## 📊 Matriz de Trazabilidad

### Historias de Usuario → Clases

| Historia | Clases Principales | Clases Secundarias |
|----------|-------------------|-------------------|
| HU-01 | `Hospital` | `Departamento`, `Paciente` |
| HU-02 | `Departamento` | `Hospital`, `Medico`, `Sala`, `EspecialidadMedica` |
| HU-03 | `Medico`, `Persona`, `Matricula` | `Departamento`, `EspecialidadMedica`, `TipoSangre` |
| HU-04 | `Paciente`, `Persona` | `Hospital`, `TipoSangre`, `HistoriaClinica` |
| HU-05 | `HistoriaClinica` | `Paciente` |
| HU-06 | `Sala` | `Departamento`, `Cita` |
| HU-07 | `Cita`, `CitaManager`, `CitaException` | `Paciente`, `Medico`, `Sala`, `EstadoCita` |
| HU-08 | `CitaManager` | `Cita`, `Medico`, `Sala` |
| HU-09 | `CitaManager` | `Medico`, `Sala`, `Departamento`, `EspecialidadMedica` |
| HU-10 | `CitaManager` | `Cita`, `Paciente`, `Medico`, `Sala` |
| HU-11 | `Cita`, `CitaManager` | Todas las entidades |
| HU-12 | `EstadoCita`, `Cita` | - |

### Historias de Usuario → Reglas de Negocio

| Historia | Reglas de Negocio |
|----------|-------------------|
| HU-01 | RN-01.1, RN-01.2, RN-01.3, RN-01.4, RN-01.5 |
| HU-02 | RN-02.1, RN-02.2, RN-02.3, RN-02.4, RN-02.5 |
| HU-03 | RN-03.1, RN-03.2, RN-03.3, RN-03.4, RN-03.5, RN-03.6 |
| HU-04 | RN-04.1, RN-04.2, RN-04.3, RN-04.4, RN-04.5 |
| HU-05 | RN-05.1, RN-05.2, RN-05.3, RN-05.4, RN-05.5 |
| HU-06 | RN-06.1, RN-06.2, RN-06.3, RN-06.4, RN-06.5 |
| HU-07 | RN-07.1, RN-07.2, RN-07.3, RN-07.4, RN-07.5 |
| HU-08 | RN-08.1, RN-08.2, RN-08.3, RN-08.4, RN-08.5 |
| HU-09 | RN-09.1, RN-09.2, RN-09.3, RN-09.4 |
| HU-10 | RN-10.1, RN-10.2, RN-10.3, RN-10.4, RN-10.5 |
| HU-11 | RN-11.1, RN-11.2, RN-11.3, RN-11.4, RN-11.5, RN-11.6 |
| HU-12 | RN-12.1, RN-12.2, RN-12.3 |

### Épicas → Historias

| Épica | Historias | Story Points |
|-------|-----------|--------------|
| Estructura Organizativa | HU-01, HU-02, HU-06 | 16 |
| Personal y Pacientes | HU-03, HU-04, HU-05 | 16 |
| Sistema de Citas | HU-07, HU-08, HU-09, HU-12 | 29 |
| Consultas y Persistencia | HU-10, HU-11 | 16 |
| **TOTAL** | **12 historias** | **77 SP** |

---

## 📚 Glosario de Términos

### Términos de Dominio

| Término | Definición |
|---------|------------|
| **Hospital** | Institución médica que contiene departamentos, salas, médicos y pacientes |
| **Departamento** | División organizativa del hospital por especialidad médica |
| **Sala** | Espacio físico donde se realizan consultas (consultorio, quirófano, etc.) |
| **Médico** | Profesional de la salud con matrícula y especialidad |
| **Paciente** | Persona que recibe atención médica en el hospital |
| **Cita** | Reserva de tiempo que vincula paciente, médico, sala y horario |
| **Historia Clínica** | Registro médico de diagnósticos, tratamientos y alergias de un paciente |
| **Matrícula** | Número de licencia profesional del médico (formato MP-NNNNNN) |
| **Especialidad Médica** | Área de especialización del médico (Cardiología, Pediatría, etc.) |
| **Estado de Cita** | Situación actual de una cita (programada, completada, cancelada, etc.) |
| **DNI** | Documento Nacional de Identidad (7-8 dígitos) |
| **Tipo de Sangre** | Clasificación sanguínea (A+, B+, O-, etc.) |

### Términos Técnicos

| Término | Definición |
|---------|------------|
| **Pydantic** | Biblioteca de validación de datos basada en type hints |
| **BaseModel** | Clase base de Pydantic para modelos validados |
| **Field Validator** | Decorador `@field_validator` para validaciones personalizadas |
| **Model Validator** | Decorador `@model_validator` para validaciones cross-field |
| **Protocol** | Tipo de interface en Python para duck typing estructurado |
| **Enum** | Enumeración que define un conjunto fijo de valores |
| **Value Object** | Objeto inmutable definido por sus valores (ej: Matricula) |
| **Entity** | Objeto con identidad única (ej: Paciente, Medico) |
| **Service** | Capa de lógica de negocio (ej: CitaManager) |
| **Repository** | Patrón para acceso a datos (implementado en CitaManager) |
| **DTO** | Data Transfer Object (CSV representa DTOs) |
| **Thread-safe** | Seguro para acceso concurrente (uso de Lock) |
| **O(1)** | Complejidad constante (acceso inmediato) |

### Abreviaciones

| Abreviatura | Significado |
|-------------|-------------|
| **HU** | Historia de Usuario |
| **CA** | Criterio de Aceptación |
| **RN** | Regla de Negocio |
| **SP** | Story Points |
| **CSV** | Comma-Separated Values |
| **ISO 8601** | Estándar de formato de fecha/hora |
| **UTC** | Coordinated Universal Time |
| **MP** | Matrícula Profesional |
| **HC** | Historia Clínica |

---

## ⚖️ Reglas de Negocio Globales

### Validaciones de Datos

| Regla | Campo | Validación | Ejemplo Válido | Ejemplo Inválido |
|-------|-------|------------|----------------|------------------|
| RN-G01 | DNI | 7-8 dígitos numéricos | "12345678" | "123" |
| RN-G02 | Matrícula | `MP-\d{4,6}` | "MP-12345" | "M-123" |
| RN-G03 | Strings | No vacíos después de trim | "Hospital" | "   " |
| RN-G04 | Fechas | No nulas | `date(2025, 1, 1)` | `None` |
| RN-G05 | Números | Positivos | `150000.00` | `-100` |

### Relaciones Bidireccionales

| Relación | Entidad A | Entidad B | Método A | Método B |
|----------|-----------|-----------|----------|----------|
| Hospital-Departamento | Hospital | Departamento | `agregar_departamento()` | `set_hospital()` |
| Hospital-Paciente | Hospital | Paciente | `agregar_paciente()` | `set_hospital()` |
| Departamento-Medico | Departamento | Medico | `agregar_medico()` | `set_departamento()` |
| Departamento-Sala | Departamento | Sala | `agregar_sala()` | `set_departamento()` |
| Paciente-HistoriaClinica | Paciente | HistoriaClinica | Auto-creación | Constructor |

### Inmutabilidad

| Entidad | Campos Inmutables | Motivo |
|---------|-------------------|--------|
| Departamento | `especialidad` | Cambiarla causaría inconsistencias |
| Sala | `numero` | Identificador único |
| Matricula | `numero` | Documento legal |
| HistoriaClinica | `numero_historia` | Identificador único |
| Persona | `dni` | Documento de identidad |

> Inmutabilidad **realmente enforced** con `Field(frozen=True)` por campo (Pydantic 2.x):
> intentar reasignar cualquiera de estos campos lanza `ValidationError`. Sólo `Matricula`
> es inmutable a nivel de modelo completo (`ConfigDict(frozen=True)`).

---

## 📈 Métricas del Proyecto

### Cobertura de Historias

- **Total de Historias**: 12
- **Historias Implementadas**: 12 (100%)
- **Total de Story Points**: 77
- **Story Points Completados**: 77 (100%)

### Distribución por Épica

| Épica | Historias | % del Total | Story Points | % SP |
|-------|-----------|-------------|--------------|------|
| Estructura Organizativa | 3 | 25% | 16 | 21% |
| Personal y Pacientes | 3 | 25% | 16 | 21% |
| Sistema de Citas | 4 | 33% | 29 | 38% |
| Consultas y Persistencia | 2 | 17% | 16 | 21% |

### Distribución por Prioridad

| Prioridad | Cantidad | Historias |
|-----------|----------|-----------|
| 🔴 CRÍTICA | 2 | HU-07, HU-08 |
| 🔴 ALTA | 5 | HU-01, HU-02, HU-03, HU-04, HU-10 |
| 🟡 MEDIA | 5 | HU-05, HU-06, HU-09, HU-11, HU-12 |

### Reglas de Negocio

- **Total de Reglas**: 60+
- **Reglas por Historia**: Promedio 5
- **Validaciones Automáticas**: 15+

---

## ✅ Estado de Implementación

### Resumen Ejecutivo

| Métrica | Valor | Estado |
|---------|-------|--------|
| Historias Completadas | 12/12 | ✅ 100% |
| Criterios de Aceptación | 76/76 | ✅ 100% |
| Reglas de Negocio | 60/60 | ✅ 100% |
| Clases Implementadas | 15 | ✅ Completo |
| Enums Implementados | 3 | ✅ Completo |
| Pruebas Automáticas | 52 tests (pytest) | ✅ Verde |
| Persistencia CSV | Implementada | ✅ Funcional |

### Checklist de Funcionalidades

#### Estructura Organizativa
- [x] HU-01: Gestión de Hospital
- [x] HU-02: Gestión de Departamentos
- [x] HU-06: Gestión de Salas

#### Personal y Pacientes
- [x] HU-03: Registro de Médicos
- [x] HU-04: Registro de Pacientes
- [x] HU-05: Historia Clínica

#### Sistema de Citas
- [x] HU-07: Programación de Citas
- [x] HU-08: Validación de Disponibilidad
- [x] HU-09: Validación de Especialidades
- [x] HU-12: Gestión de Estados

#### Consultas y Persistencia
- [x] HU-10: Consulta de Citas
- [x] HU-11: Persistencia de Datos

---

## 🎯 Criterios de Éxito del Proyecto

### Funcionales
- ✅ Todas las historias de usuario implementadas
- ✅ Todas las validaciones de negocio funcionando
- ✅ Persistencia CSV operacional
- ✅ Consultas optimizadas (O(1))

### No Funcionales
- ✅ Código documentado con docstrings
- ✅ Type hints en todas las funciones
- ✅ Patrones de diseño aplicados correctamente
- ✅ Thread-safety implementado
- ✅ Validación automática con Pydantic 2.x
- ✅ Dependencias mínimas (solo Pydantic + stdlib)

### Calidad
- ✅ Sin errores en ejecución del demo
- ✅ Mensajes de error descriptivos
- ✅ Código limpio y mantenible
- ✅ Arquitectura extensible

---

<div align="center">

**Historias de Usuario - v2.0**

Sistema de Gestión Hospitalaria

**12 Historias | 77 Story Points | 100% Completado**

---

*Documentación generada para proyecto académico*
*Python 3.8+ | Arquitectura Limpia | Patrones de Diseño*

[⬆ Volver arriba](#-historias-de-usuario---sistema-de-gestión-hospitalaria)

</div>