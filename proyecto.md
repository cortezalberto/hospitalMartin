# 📚 Proyecto — Sistema de Gestión Hospitalaria

**Versión**: 2.0 · **Fecha**: 2026 · **Naturaleza**: Proyecto académico (Python + Pydantic 2.x)

> ⚠️ **Documento generado automáticamente** por `build_proyecto.py`. **No lo edites a mano:**
> modificá los archivos fuente (`VISION_Y_ALCANCE.md`, `HISTORIAS_USUARIO.md`,
> `CASOS_DE_USO.md`, `REGLAS_NEGOCIO.md`, `DIAGRAMA_CLASES.md`, `DIAGRAMA_ESTADOS.md`, `DIAGRAMA_SECUENCIA.md`) y regeneralo con `python build_proyecto.py`.

Documento integral del proyecto: reúne en un solo lugar el marco estratégico, las historias de usuario, los casos de uso y las reglas de negocio. Cada parte conserva su contenido completo; las referencias cruzadas apuntan a las secciones internas de este documento. La guía técnica de desarrollo permanece aparte en `CLAUDE.md`.

## 📑 Índice general

1. [Parte 1 — Misión, Visión y Alcance](#parte-vision) — *el marco estratégico: por qué existe y hasta dónde llega.*
2. [Parte 2 — Historias de Usuario](#parte-historias) — *el qué y el porqué, con criterios de aceptación.*
3. [Parte 3 — Casos de Uso](#parte-casos) — *el cómo se usa, con flujos paso a paso.*
4. [Parte 4 — Reglas de Negocio](#parte-reglas) — *las reglas en seco con su enforcement.*
5. [Parte 5 — Diagrama de Clases (UML)](#parte-diagrama) — *la estructura del código: clases, herencia y relaciones.*
6. [Parte 6 — Diagramas de Estados (UML)](#parte-estados) — *los ciclos de vida: estados de la cita y operatividad.*
7. [Parte 7 — Diagramas de Secuencia (UML)](#parte-secuencia) — *los flujos dinámicos: cómo colaboran los objetos en el tiempo.*



---

<a id="parte-vision"></a>

## 🎯 Misión, Visión, Objetivos y Alcance — Sistema de Gestión Hospitalaria

**Proyecto**: Sistema de Gestión Hospitalaria
**Versión**: 2.0 · **Fecha**: 2026
**Naturaleza**: Proyecto académico (modelo de dominio en Python + Pydantic 2.x)

Este documento define el **marco estratégico** del sistema: su razón de ser, hacia dónde apunta, qué se propone lograr y, sobre todo, **dónde están sus límites**. Las funcionalidades concretas se detallan en [`HISTORIAS_USUARIO.md`](#parte-historias), [`CASOS_DE_USO.md`](#parte-casos) y [`REGLAS_NEGOCIO.md`](#parte-reglas).

---

### 🧭 Misión

Proveer un **modelo de dominio robusto y rigurosamente validado** para la gestión de la estructura organizativa de un hospital —departamentos, salas, personal médico y pacientes— y para la **programación de citas médicas** con reglas de negocio explícitas y verificables.

De forma deliberada, el sistema cumple además una **misión educativa**: servir como referencia clara y honesta de arquitectura limpia, separación de capas, patrones de diseño y validación declarativa con Pydantic, donde *cada requisito es trazable hasta el código y cada regla está respaldada por pruebas*.

### 🔭 Visión

Evolucionar desde un **núcleo de dominio en memoria** hacia una **plataforma de gestión hospitalaria completa** —con persistencia en base de datos, API de servicios y control de acceso— **sin sacrificar nunca** los principios que le dan valor: integridad de datos garantizada por el modelo, reglas de negocio explícitas y la trazabilidad requisito → regla → código → prueba.

Que el proyecto sea, para quien lo lea, un ejemplo de cómo se construye software mantenible: el código dice la verdad, la documentación no miente, y las pruebas lo demuestran.

---

### 🎯 Objetivos del sistema (generales)

1. **Modelar fielmente** el dominio hospitalario (hospital, departamentos, salas, médicos, pacientes, historias clínicas y citas) con entidades ricas y bien delimitadas.
2. **Garantizar la integridad de los datos** mediante validación automática en el momento de la creación y de la modificación.
3. **Hacer explícitas y verificables** las reglas de negocio, especialmente las que rigen la programación de citas.
4. **Optimizar la consulta** de información mediante índices de acceso directo (O(1)).
5. **Permitir la persistencia** e interoperabilidad de los datos de citas en un formato estándar (CSV).
6. **Mantener la calidad** del software: código documentado, type hints completos y una suite de pruebas automatizadas que respalde cada regla.

---

### ✅ Objetivos específicos

Concretos, acotados y medibles:

| # | Objetivo específico | Cómo se verifica |
|---|---------------------|------------------|
| OE-1 | Validar todo dato de entrada al instanciar entidades (DNI `^\d{7,8}$`, matrícula `^MP-\d{4,6}$`, campos obligatorios no vacíos, costo > 0). | Validadores Pydantic + tests de `test_entidades.py` |
| OE-2 | Garantizar la **inmutabilidad** de los identificadores de identidad (`dni`, `numero` de sala, `especialidad` de departamento, `numero_historia`, matrícula). | `Field(frozen=True)` + tests de `test_invariantes.py` |
| OE-3 | Asegurar la **unicidad** de DNI (pacientes y médicos) y de nombre de departamento, y las relaciones exclusivas (un paciente↔un hospital, un médico↔un departamento). | Chequeos en `agregar_*` + tests |
| OE-4 | Aplicar las **5 validaciones de negocio** al programar una cita: fecha futura, costo positivo, disponibilidad del médico (≥2 h), disponibilidad de la sala (≥2 h) y compatibilidad de especialidad. | `CitaManager.programar_cita` + `test_cita_manager.py` |
| OE-5 | Resolver las **consultas de citas en O(1)** mediante triple indexación (por paciente, médico y sala), devolviendo copias defensivas. | Índices `dict` en `CitaManager` + tests |
| OE-6 | Auto-generar la **historia clínica** de cada paciente con formato `HC-{DNI}-{AÑO}`. | `@model_validator` en `Paciente` + tests |
| OE-7 | Persistir y recuperar citas en **CSV** (UTF-8, ISO 8601, escape de comas) con re-vinculación de entidades al cargar. | `guardar_citas`/`cargar_citas` + `test_persistencia.py` |
| OE-8 | Operar de forma **thread-safe** en la programación de citas. | `threading.Lock` en `CitaManager` |
| OE-9 | Mantener la **trazabilidad** requisito → código mediante etiquetas `[HU-XX]` y `RN-XX.X` en el código. | Comentarios en `python_hospital/` + matriz en `HISTORIAS_USUARIO.md` |

---

### 📦 Alcance del sistema (qué incluye)

El sistema **SÍ** cubre:

- **Estructura organizativa:** creación de hospital, departamentos por especialidad y salas (con número único por departamento).
- **Gestión de personal:** registro de médicos con matrícula y especialidad, y su asignación a departamentos compatibles.
- **Gestión de pacientes:** registro con datos de contacto obligatorios e historia clínica auto-generada.
- **Historia clínica:** registro incremental de diagnósticos, tratamientos y alergias (sólo se agregan).
- **Programación de citas:** con las 5 validaciones de negocio y estado inicial `PROGRAMADA`.
- **Ciclo de vida de la cita:** cambio de estado entre los 5 estados definidos.
- **Consultas optimizadas:** citas por paciente, médico o sala en O(1).
- **Persistencia:** guardado y carga de citas en archivos CSV.
- **Concurrencia básica:** seguridad de hilos en la programación de citas.

---

### 🚧 Límites del sistema (qué NO incluye)

#### Fuera de alcance (funcional)

El sistema **NO** contempla:

- ❌ Facturación, cobros ni gestión de pagos.
- ❌ Gestión de inventario o insumos médicos.
- ❌ Integración con equipos o dispositivos médicos.
- ❌ Gestión de turnos/horarios del personal (agenda laboral).
- ❌ Auditoría completa ni historial de cambios (versionado de datos).
- ❌ Notificaciones automáticas (email, SMS, push).
- ❌ Interfaz gráfica de usuario (GUI) ni interfaz de línea de comandos interactiva.
- ❌ Autenticación, autorización ni gestión de roles de usuario.
- ❌ Reportes, estadísticas avanzadas o tableros (más allá del resumen del demo).

#### Restricciones técnicas (límites de la implementación actual)

- **Almacenamiento en memoria:** los datos viven en el proceso; sólo las *citas* se persisten (CSV). No hay base de datos.
- **Sin capa de servicio remota:** no expone API REST ni RPC; el acceso es por la API de las clases (ver nota en `CASOS_DE_USO.md`).
- **Proceso único:** el `threading.Lock` protege la programación de citas, pero el sistema no está diseñado ni probado para alta concurrencia ni para múltiples procesos.
- **Fechas sin zona horaria:** se usa `datetime` *naive* (hora local); no hay manejo de zonas horarias (UTC/timezone-aware).
- **Unicidad de DNI de médico:** se valida a nivel de todo el hospital cuando el departamento ya está vinculado a uno; en caso contrario, sólo dentro del departamento.
- **Invariantes operativos no bloqueantes:** "el hospital/departamento necesita ≥1 departamento/sala" se ofrece como verificación consultable (`esta_operativo()`), no como bloqueo en la construcción.
- **Ejecución como módulo:** debe ejecutarse con `python -m python_hospital.main` desde la raíz del repositorio (imports relativos).

---

### 🧱 Marco tecnológico

| Aspecto | Definición |
|---------|------------|
| Lenguaje | Python 3.8+ (verificado en 3.14) |
| Validación de datos | Pydantic 2.x (`BaseModel`, `Field`, validadores, `ConfigDict`) |
| Persistencia | Archivos CSV (UTF-8, ISO 8601) |
| Concurrencia | `threading.Lock` (programación de citas) |
| Pruebas | `pytest` (52 tests; entidades, reglas de negocio y persistencia) |
| Arquitectura | Dos capas — dominio (`entidades/`) y servicio (`servicio/`) — sin framework |

---

*Documento estratégico del proyecto. Las definiciones aquí establecidas enmarcan las historias de usuario, los casos de uso y las reglas de negocio. Toda funcionalidad fuera del alcance declarado requiere una revisión explícita de este documento antes de su implementación.*



---

<a id="parte-historias"></a>

## 📖 Historias de Usuario - Sistema de Gestión Hospitalaria

**Proyecto**: Sistema de Gestión Hospitalaria
**Versión**: 2.0
**Fecha**: 2026
**Metodología**: Agile/Scrum

---

### 📑 Tabla de Contenidos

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

### 🎯 Resumen Ejecutivo

#### Propósito del Sistema

Desarrollar un sistema integral de gestión hospitalaria que permita administrar la estructura organizativa de un hospital, gestionar el personal médico y los pacientes, programar y controlar citas médicas con validaciones complejas de reglas de negocio.

#### Objetivos del Proyecto

1. ✅ **Digitalizar** la gestión de citas médicas del hospital
2. ✅ **Optimizar** la asignación de recursos (médicos, salas, horarios)
3. ✅ **Garantizar** la integridad de datos con validaciones exhaustivas
4. ✅ **Facilitar** consultas rápidas de información (O(1))
5. ✅ **Persistir** información crítica en formato interoperable (CSV)

#### Alcance

- ✅ Gestión de estructura hospitalaria (hospital, departamentos, salas)
- ✅ Registro de personal médico con especialidades
- ✅ Registro de pacientes con historias clínicas
- ✅ Programación de citas con validaciones de negocio
- ✅ Consultas optimizadas por múltiples criterios
- ✅ Persistencia de datos en CSV

#### Fuera de Alcance (v1.0)

- ❌ Facturación y pagos
- ❌ Gestión de inventario médico
- ❌ Integración con equipos médicos
- ❌ Sistema de turnos de personal
- ❌ Historial de cambios (auditoría completa)
- ❌ Notificaciones automáticas
- ❌ Interfaz gráfica de usuario

---

### 🗂️ Épicas del Proyecto

#### Épica 1: Estructura Organizativa del Hospital
**Objetivo**: Modelar la estructura jerárquica del hospital
**Historias**: HU-01, HU-02, HU-06

#### Épica 2: Gestión de Personal y Pacientes
**Objetivo**: Registrar y gestionar médicos y pacientes
**Historias**: HU-03, HU-04, HU-05

#### Épica 3: Sistema de Citas Médicas
**Objetivo**: Programar citas con validaciones complejas
**Historias**: HU-07, HU-08, HU-09, HU-12

#### Épica 4: Consultas y Persistencia de Datos
**Objetivo**: Consultar información y persistir datos
**Historias**: HU-10, HU-11

---

### 📋 Historias de Usuario

---

### Épica 1: Estructura Organizativa del Hospital

---

#### HU-01: Gestión de Hospital

**Como** administrador del sistema
**Quiero** gestionar la información básica del hospital (nombre, dirección, teléfono)
**Para** tener una entidad central que contenga toda la estructura organizativa

##### Criterios de Aceptación

- [x] **CA-01.1**: El sistema permite crear un hospital con nombre, dirección y teléfono
- [x] **CA-01.2**: El hospital puede contener múltiples departamentos
- [x] **CA-01.3**: El hospital puede registrar múltiples pacientes
- [x] **CA-01.4**: Se pueden consultar todos los departamentos del hospital
- [x] **CA-01.5**: Se pueden consultar todos los pacientes registrados
- [x] **CA-01.6**: El sistema valida que los campos obligatorios no sean nulos ni vacíos

##### Reglas de Negocio

- **RN-01.1**: El nombre del hospital es obligatorio y no puede estar vacío
- **RN-01.2**: La dirección del hospital es obligatoria
- **RN-01.3**: El teléfono del hospital es obligatorio
- **RN-01.4**: El hospital debe tener al menos un departamento para operar
- **RN-01.5**: Las relaciones hospital-departamento y hospital-paciente son bidireccionales

##### Ejemplos de Uso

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

##### Tareas Técnicas

- [x] Crear clase `Hospital` con atributos básicos
- [x] Implementar validaciones con Pydantic (`Field` / `@field_validator`)
- [x] Implementar método `agregar_departamento()` (con nombre único, RN-02.4)
- [x] Implementar método `agregar_paciente()` (con DNI único y hospital exclusivo)
- [x] Implementar getters que retornen copias defensivas
- [x] Implementar `esta_operativo()` (RN-01.4: requiere ≥1 departamento operativo)
- [x] Implementar `__str__` y `__repr__`

##### Clases Relacionadas

- `Hospital` (principal)
- `Departamento` (contenido)
- `Paciente` (registrado)

##### Prioridad

🔴 **ALTA** - Entidad raíz del sistema

##### Estimación

**5 Story Points**

---

#### HU-02: Gestión de Departamentos

**Como** administrador del hospital
**Quiero** organizar el hospital en departamentos especializados (Cardiología, Pediatría, etc.)
**Para** agrupar médicos y salas por especialidad médica

##### Criterios de Aceptación

- [x] **CA-02.1**: Cada departamento tiene un nombre y una especialidad médica
- [x] **CA-02.2**: La especialidad del departamento es inmutable (no se puede cambiar)
- [x] **CA-02.3**: Solo se pueden asignar médicos con especialidad compatible
- [x] **CA-02.4**: Un departamento puede tener múltiples salas
- [x] **CA-02.5**: Un departamento puede tener múltiples médicos
- [x] **CA-02.6**: Se puede crear una sala directamente desde el departamento
- [x] **CA-02.7**: El sistema rechaza agregar médicos con especialidad diferente

##### Reglas de Negocio

- **RN-02.1**: La especialidad del departamento es inmutable después de la creación
- **RN-02.2**: Solo se pueden asignar médicos cuya especialidad coincida con la del departamento
- **RN-02.3**: Un departamento debe tener al menos una sala para funcionar
- **RN-02.4**: El nombre del departamento debe ser único dentro del hospital
- **RN-02.5**: Las relaciones departamento-médico y departamento-sala son bidireccionales

##### Ejemplos de Uso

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

##### Tareas Técnicas

- [x] Crear clase `Departamento` con Pydantic `BaseModel`
- [x] Hacer la `especialidad` inmutable con `Field(frozen=True)` (RN-02.1)
- [x] Implementar `agregar_medico()` con validación de especialidad, DNI único (RN-03.1) y departamento exclusivo (RN-03.4)
- [x] Implementar método `crear_sala()`
- [x] Implementar método `agregar_sala()`
- [x] Validar que no se repitan números de sala
- [x] Implementar `esta_operativo()` (RN-02.3: requiere ≥1 sala)
- [x] Implementar getters con copias defensivas

##### Clases Relacionadas

- `Departamento` (principal)
- `Hospital` (contenedor)
- `Medico` (asignado)
- `Sala` (contenida)
- `EspecialidadMedica` (enum)

##### Prioridad

🔴 **ALTA** - Estructura fundamental del sistema

##### Estimación

**8 Story Points**

---

#### HU-06: Gestión de Salas

**Como** administrador del hospital
**Quiero** gestionar las salas físicas del hospital (consultorios, quirófanos, emergencias)
**Para** asignarlas a departamentos y programar citas en ellas

##### Criterios de Aceptación

- [x] **CA-06.1**: Cada sala tiene un número identificador único y un tipo
- [x] **CA-06.2**: Una sala pertenece exclusivamente a un departamento
- [x] **CA-06.3**: El número de sala es inmutable
- [x] **CA-06.4**: El tipo de sala es descriptivo (no afecta funcionalidad)
- [x] **CA-06.5**: Se pueden consultar las citas programadas en una sala
- [x] **CA-06.6**: El sistema valida que el número de sala no esté vacío

##### Reglas de Negocio

- **RN-06.1**: La sala pertenece exclusivamente a un departamento (no puede cambiar)
- **RN-06.2**: El número de sala es inmutable después de la creación
- **RN-06.3**: El tipo de sala es descriptivo y no afecta la funcionalidad del sistema
- **RN-06.4**: Una sala puede tener múltiples citas programadas (en horarios diferentes)
- **RN-06.5**: Dos salas pueden tener el mismo tipo pero no el mismo número

##### Ejemplos de Uso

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

##### Tareas Técnicas

- [x] Crear clase `Sala` con Pydantic `BaseModel`
- [x] Implementar validaciones con `@field_validator`
- [x] Implementar método `set_departamento()` (bidireccional)
- [x] Implementar método `add_cita()`
- [x] Implementar método `get_citas()` con copia defensiva
- [x] Implementar `__str__` y `__repr__`
- [x] Implementar `__hash__` y `__eq__` personalizados

##### Clases Relacionadas

- `Sala` (principal)
- `Departamento` (contenedor)
- `Cita` (programada en sala)

##### Prioridad

🟡 **MEDIA** - Necesaria para programar citas

##### Estimación

**3 Story Points**

---

### Épica 2: Gestión de Personal y Pacientes

---

#### HU-03: Registro de Médicos

**Como** administrador de personal
**Quiero** registrar médicos con sus datos personales, matrícula profesional y especialidad
**Para** asignarlos a departamentos y poder programar citas con ellos

##### Criterios de Aceptación

- [x] **CA-03.1**: Se pueden registrar médicos con nombre, apellido, DNI, fecha de nacimiento y tipo de sangre
- [x] **CA-03.2**: Cada médico tiene una matrícula profesional única (formato MP-NNNNNN)
- [x] **CA-03.3**: Cada médico tiene una especialidad médica
- [x] **CA-03.4**: El DNI del médico debe tener 7-8 dígitos
- [x] **CA-03.5**: La matrícula debe seguir el formato MP- seguido de 4-6 dígitos
- [x] **CA-03.6**: Se puede consultar el nombre completo del médico
- [x] **CA-03.7**: Se puede calcular la edad del médico automáticamente
- [x] **CA-03.8**: El sistema valida que todos los campos obligatorios estén completos

##### Reglas de Negocio

- **RN-03.1**: El DNI debe ser único en el sistema (7-8 dígitos numéricos)
- **RN-03.2**: La matrícula profesional debe seguir el formato `MP-\d{4,6}`
- **RN-03.3**: La especialidad del médico debe coincidir con el departamento al que se asigna
- **RN-03.4**: Un médico solo puede pertenecer a un departamento a la vez
- **RN-03.5**: La matrícula profesional es inmutable
- **RN-03.6**: El médico hereda validaciones de la clase Persona

##### Ejemplos de Uso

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

##### Validaciones Implementadas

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

##### Tareas Técnicas

- [x] Crear clase abstracta `Persona` con Pydantic + ABC
- [x] Crear clase `Medico` que hereda de `Persona`
- [x] Crear clase `Matricula` con Pydantic y `@field_validator`
- [x] Implementar propiedad `nombre_completo`
- [x] Implementar propiedad `edad` (calculada)
- [x] Implementar validación de DNI con `Field(pattern=...)`
- [x] Implementar validación de matrícula con `@field_validator`
- [x] Implementar `__hash__` y `__eq__` personalizados
- [x] Implementar método `set_departamento()` (bidireccional)

##### Clases Relacionadas

- `Persona` (clase base abstracta)
- `Medico` (principal)
- `Matricula` (value object)
- `EspecialidadMedica` (enum)
- `TipoSangre` (enum)
- `Departamento` (contenedor)

##### Prioridad

🔴 **ALTA** - Fundamental para el sistema de citas

##### Estimación

**8 Story Points**

---

#### HU-04: Registro de Pacientes

**Como** recepcionista del hospital
**Quiero** registrar pacientes con sus datos personales y de contacto
**Para** poder programar citas médicas para ellos

##### Criterios de Aceptación

- [x] **CA-04.1**: Se pueden registrar pacientes con nombre, apellido, DNI, fecha de nacimiento y tipo de sangre
- [x] **CA-04.2**: Cada paciente tiene teléfono y dirección **obligatorios** (`Field(..., min_length=1)`)
- [x] **CA-04.3**: El DNI del paciente debe tener 7-8 dígitos
- [x] **CA-04.4**: Se puede consultar el nombre completo del paciente
- [x] **CA-04.5**: Se puede calcular la edad del paciente automáticamente
- [x] **CA-04.6**: Al crear un paciente se genera automáticamente su historia clínica
- [x] **CA-04.7**: El sistema valida que los campos obligatorios no estén vacíos

##### Reglas de Negocio

- **RN-04.1**: El DNI debe ser único en el sistema (7-8 dígitos numéricos)
- **RN-04.2**: El teléfono y la dirección son obligatorios y no pueden estar vacíos
- **RN-04.3**: Un paciente solo puede estar registrado en un hospital a la vez
- **RN-04.4**: La historia clínica se auto-genera con formato HC-{DNI}-{AÑO}
- **RN-04.5**: El paciente hereda validaciones de la clase Persona

##### Ejemplos de Uso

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

##### Tareas Técnicas

- [x] Crear clase `Paciente` que hereda de `Persona`
- [x] Implementar auto-generación de historia clínica con `@model_validator`
- [x] Implementar `__hash__` y `__eq__` personalizados
- [x] Implementar validaciones heredadas de Persona con Pydantic
- [x] Implementar método `set_hospital()` (bidireccional)
- [x] Implementar lista de citas del paciente

##### Clases Relacionadas

- `Persona` (clase base abstracta)
- `Paciente` (principal)
- `HistoriaClinica` (auto-generada)
- `TipoSangre` (enum)
- `Hospital` (contenedor)
- `Cita` (programada para el paciente)

##### Prioridad

🔴 **ALTA** - Fundamental para el sistema de citas

##### Estimación

**5 Story Points**

---

#### HU-05: Historia Clínica

**Como** médico
**Quiero** que cada paciente tenga una historia clínica para registrar diagnósticos, tratamientos y alergias
**Para** tener un registro completo del historial médico del paciente

##### Criterios de Aceptación

- [x] **CA-05.1**: Cada paciente tiene una historia clínica única
- [x] **CA-05.2**: La historia clínica se genera automáticamente con formato HC-{DNI}-{AÑO}
- [x] **CA-05.3**: Se pueden agregar diagnósticos a la historia clínica
- [x] **CA-05.4**: Se pueden agregar tratamientos a la historia clínica
- [x] **CA-05.5**: Se pueden agregar alergias a la historia clínica
- [x] **CA-05.6**: El número de historia clínica es inmutable
- [x] **CA-05.7**: Se puede consultar la lista completa de diagnósticos, tratamientos y alergias

##### Reglas de Negocio

- **RN-05.1**: El número de historia clínica sigue el formato `HC-{DNI}-{AÑO}`
- **RN-05.2**: El número de historia clínica es inmutable después de la creación
- **RN-05.3**: Una historia clínica pertenece exclusivamente a un paciente
- **RN-05.4**: Los diagnósticos, tratamientos y alergias son listas que pueden crecer
- **RN-05.5**: La fecha de creación se registra automáticamente

##### Ejemplos de Uso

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

##### Tareas Técnicas

- [x] Crear clase `HistoriaClinica` con Pydantic `BaseModel`
- [x] Implementar auto-generación de número con validación
- [x] Implementar listas mutables para diagnósticos, tratamientos, alergias
- [x] Implementar métodos `agregar_diagnostico()`, `agregar_tratamiento()`, `agregar_alergia()`
- [x] Implementar getters con copias defensivas
- [x] Integrar creación automática en `Paciente` con `@model_validator`

##### Clases Relacionadas

- `HistoriaClinica` (principal)
- `Paciente` (propietario)

##### Prioridad

🟡 **MEDIA** - Mejora la gestión médica

##### Estimación

**3 Story Points**

---

### Épica 3: Sistema de Citas Médicas

---

#### HU-07: Programación de Citas

**Como** recepcionista
**Quiero** programar citas médicas vinculando paciente, médico, sala, fecha/hora y costo
**Para** coordinar las consultas médicas del hospital

##### Criterios de Aceptación

- [x] **CA-07.1**: Se pueden programar citas especificando paciente, médico, sala, fecha/hora y costo
- [x] **CA-07.2**: La fecha/hora de la cita debe ser en el futuro
- [x] **CA-07.3**: El costo de la cita debe ser positivo (mayor que cero)
- [x] **CA-07.4**: Se pueden agregar observaciones opcionales a la cita
- [x] **CA-07.5**: La cita se crea con estado inicial PROGRAMADA
- [x] **CA-07.6**: El sistema rechaza citas con fecha pasada
- [x] **CA-07.7**: El sistema rechaza citas con costo negativo o cero

##### Reglas de Negocio

- **RN-07.1**: La fecha/hora debe ser estrictamente en el futuro (no se permiten citas en el pasado)
- **RN-07.2**: El costo debe ser mayor que cero (tipo Decimal para precisión)
- **RN-07.3**: El estado inicial de toda cita es PROGRAMADA
- **RN-07.4**: Las observaciones son opcionales pero pueden contener información relevante
- **RN-07.5**: Una cita vincula exactamente un paciente, un médico y una sala

##### Ejemplos de Uso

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

##### Validaciones Implementadas

| Validación | Condición | Excepción |
|------------|-----------|-----------|
| Fecha futura | `fecha_hora > datetime.now()` | CitaException |
| Costo positivo | `costo > 0` | CitaException |
| Paciente no nulo | `paciente is not None` | ValueError |
| Médico no nulo | `medico is not None` | ValueError |
| Sala no nula | `sala is not None` | ValueError |

##### Tareas Técnicas

- [x] Crear clase `Cita` con Pydantic `BaseModel`
- [x] Crear enum `EstadoCita` con 5 estados (compatibles con Pydantic)
- [x] Crear excepción personalizada `CitaException`
- [x] Implementar validación de fecha futura en `CitaManager`
- [x] Implementar validación de costo positivo con `Field(..., gt=0)`
- [x] Implementar método `set_estado()`
- [x] Implementar método `to_csv_string()` para serialización

##### Clases Relacionadas

- `Cita` (principal)
- `CitaManager` (servicio)
- `CitaException` (excepción)
- `EstadoCita` (enum)
- `Paciente`, `Medico`, `Sala` (entidades vinculadas)

##### Prioridad

🔴 **CRÍTICA** - Funcionalidad core del sistema

##### Estimación

**8 Story Points**

---

#### HU-08: Validación de Disponibilidad

**Como** recepcionista
**Quiero** que el sistema valide automáticamente la disponibilidad de médicos y salas
**Para** evitar conflictos de horarios y dobles reservas

##### Criterios de Aceptación

- [x] **CA-08.1**: El sistema verifica que el médico no tenga otra cita en las 2 horas previas o posteriores
- [x] **CA-08.2**: El sistema verifica que la sala no esté ocupada en las 2 horas previas o posteriores
- [x] **CA-08.3**: El sistema rechaza citas si el médico no está disponible
- [x] **CA-08.4**: El sistema rechaza citas si la sala no está disponible
- [x] **CA-08.5**: El mensaje de error indica claramente el motivo del rechazo
- [x] **CA-08.6**: La validación se realiza automáticamente al programar la cita

##### Reglas de Negocio

- **RN-08.1**: Debe haber al menos 2 horas de diferencia entre citas del mismo médico
- **RN-08.2**: Debe haber al menos 2 horas de diferencia entre citas en la misma sala
- **RN-08.3**: La validación usa valor absoluto de la diferencia de tiempo
- **RN-08.4**: Se considera la diferencia en segundos y se convierte a horas
- **RN-08.5**: Si hay conflicto, la cita no se programa y se lanza excepción

##### Ejemplos de Uso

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

##### Algoritmo de Validación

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

##### Tareas Técnicas

- [x] Implementar método `_es_medico_disponible()` en CitaManager
- [x] Implementar método `_es_sala_disponible()` en CitaManager
- [x] Usar `abs()` y `total_seconds()` para cálculo de diferencia
- [x] Integrar validaciones en `programar_cita()`
- [x] Crear mensajes de error descriptivos

##### Clases Relacionadas

- `CitaManager` (implementa validaciones)
- `Cita` (entidad validada)
- `Medico` (disponibilidad validada)
- `Sala` (disponibilidad validada)

##### Prioridad

🔴 **CRÍTICA** - Evita conflictos de horarios

##### Estimación

**13 Story Points** (complejidad alta)

---

#### HU-09: Validación de Especialidades

**Como** administrador del sistema
**Quiero** que el sistema valide que la especialidad del médico coincida con el departamento de la sala
**Para** garantizar que las consultas se realicen en el contexto apropiado

##### Criterios de Aceptación

- [x] **CA-09.1**: El sistema verifica que el médico y la sala tengan especialidades compatibles
- [x] **CA-09.2**: Se rechaza la cita si la especialidad del médico no coincide con el departamento de la sala
- [x] **CA-09.3**: El mensaje de error indica las especialidades en conflicto
- [x] **CA-09.4**: La validación se realiza automáticamente al programar la cita

##### Reglas de Negocio

- **RN-09.1**: La especialidad del médico debe ser igual a la especialidad del departamento al que pertenece la sala
- **RN-09.2**: Cardiólogo solo puede atender en salas del departamento de Cardiología
- **RN-09.3**: Pediatra solo puede atender en salas del departamento de Pediatría
- **RN-09.4**: Esta regla aplica para todas las especialidades sin excepción

##### Ejemplos de Uso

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

##### Algoritmo de Validación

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

##### Tareas Técnicas

- [x] Validar la compatibilidad de especialidad en línea dentro de `programar_cita()`
- [x] Comparar enums de especialidad correctamente (`medico.especialidad != sala.get_departamento().especialidad`)
- [x] Crear mensaje de error descriptivo con nombres de especialidades

##### Clases Relacionadas

- `CitaManager` (implementa validación)
- `Medico` (tiene especialidad)
- `Sala` (pertenece a departamento con especialidad)
- `Departamento` (tiene especialidad)
- `EspecialidadMedica` (enum comparado)

##### Prioridad

🟡 **ALTA** - Garantiza coherencia del sistema

##### Estimación

**5 Story Points**

---

#### HU-12: Gestión de Estados de Cita

**Como** personal médico
**Quiero** gestionar el estado de las citas (programada, en curso, completada, cancelada, no asistió)
**Para** llevar un seguimiento del ciclo de vida de cada cita

##### Criterios de Aceptación

- [x] **CA-12.1**: Una cita puede estar en uno de 5 estados: PROGRAMADA, EN_CURSO, COMPLETADA, CANCELADA, NO_ASISTIO
- [x] **CA-12.2**: El estado inicial de toda cita es PROGRAMADA
- [x] **CA-12.3**: Se puede cambiar el estado de una cita mediante el método `set_estado()`
- [x] **CA-12.4**: Cada estado tiene una descripción legible
- [x] **CA-12.5**: El estado se persiste correctamente en el CSV

##### Reglas de Negocio

- **RN-12.1**: Toda cita nueva tiene estado PROGRAMADA por defecto
- **RN-12.2**: Los estados posibles son:
  - **PROGRAMADA**: Cita confirmada y pendiente
  - **EN_CURSO**: Cita actualmente en progreso
  - **COMPLETADA**: Cita finalizada exitosamente
  - **CANCELADA**: Cita cancelada por paciente o médico
  - **NO_ASISTIO**: Paciente no asistió a la cita
- **RN-12.3**: No hay restricciones de transición entre estados (sistema simple)

##### Ejemplos de Uso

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

##### Estados Disponibles

| Estado | Descripción | Uso |
|--------|-------------|-----|
| `PROGRAMADA` | Cita programada y confirmada | Estado inicial |
| `EN_CURSO` | Cita en curso | Paciente siendo atendido |
| `COMPLETADA` | Cita completada exitosamente | Consulta finalizada |
| `CANCELADA` | Cita cancelada | Cancelación anticipada |
| `NO_ASISTIO` | Paciente no asistió | Ausencia del paciente |

##### Tareas Técnicas

- [x] Crear enum `EstadoCita` con 5 valores
- [x] Implementar método `get_descripcion()` en cada estado
- [x] Implementar método `set_estado()` en clase Cita
- [x] Integrar estado en serialización CSV
- [x] Integrar estado en deserialización CSV

##### Clases Relacionadas

- `EstadoCita` (enum principal)
- `Cita` (tiene estado)
- `CitaManager` (gestiona citas con estados)

##### Prioridad

🟡 **MEDIA** - Mejora el seguimiento de citas

##### Estimación

**3 Story Points**

---

### Épica 4: Consultas y Persistencia de Datos

---

#### HU-10: Consulta de Citas

**Como** usuario del sistema
**Quiero** consultar citas por paciente, médico o sala de forma eficiente
**Para** obtener información rápidamente sin recorrer todas las citas

##### Criterios de Aceptación

- [x] **CA-10.1**: Se pueden consultar todas las citas de un paciente específico
- [x] **CA-10.2**: Se pueden consultar todas las citas de un médico específico
- [x] **CA-10.3**: Se pueden consultar todas las citas en una sala específica
- [x] **CA-10.4**: Las consultas son eficientes (complejidad O(1))
- [x] **CA-10.5**: Se puede obtener la lista completa de todas las citas del sistema
- [x] **CA-10.6**: Las listas retornadas son copias (no modificables externamente)

##### Reglas de Negocio

- **RN-10.1**: Las consultas usan índices hash para obtener resultados en O(1)
- **RN-10.2**: El sistema mantiene tres índices: por paciente, por médico, por sala
- **RN-10.3**: Las listas retornadas son copias defensivas (inmutables)
- **RN-10.4**: Si no hay citas para una entidad, se retorna lista vacía
- **RN-10.5**: Los índices se actualizan automáticamente al programar citas

##### Ejemplos de Uso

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

##### Estructura de Índices

```python
class CitaManager:
    def __init__(self):
        self.citas: List[Cita] = []
        self.citas_por_paciente: Dict[Paciente, List[Cita]] = {}
        self.citas_por_medico: Dict[Medico, List[Cita]] = {}
        self.citas_por_sala: Dict[Sala, List[Cita]] = {}
        self._lock = Lock()
```

##### Complejidad Computacional

| Operación | Complejidad | Explicación |
|-----------|-------------|-------------|
| `get_citas_por_paciente()` | O(1) | Lookup O(1) en el índice; la copia defensiva añade O(k) |
| `get_citas_por_medico()` | O(1) | Lookup O(1) en el índice; la copia defensiva añade O(k) |
| `get_citas_por_sala()` | O(1) | Lookup O(1) en el índice; la copia defensiva añade O(k) |
| `.citas` (atributo) | O(1) | Lista pública con todas las citas |

##### Tareas Técnicas

- [x] Crear tres diccionarios de índices en CitaManager
- [x] Implementar método `get_citas_por_paciente()`
- [x] Implementar método `get_citas_por_medico()`
- [x] Implementar método `get_citas_por_sala()`
- [x] Exponer todas las citas vía el atributo `.citas`
- [x] Retornar copias con `.copy()` en los métodos `get_citas_por_*`
- [x] Actualizar índices en `programar_cita()`

##### Clases Relacionadas

- `CitaManager` (implementa consultas)
- `Cita` (entidad consultada)
- `Paciente`, `Medico`, `Sala` (llaves de índices)

##### Prioridad

🔴 **ALTA** - Funcionalidad core del sistema

##### Estimación

**8 Story Points**

---

#### HU-11: Persistencia de Datos

**Como** administrador del sistema
**Quiero** guardar y cargar citas desde archivos CSV
**Para** persistir la información entre sesiones y permitir interoperabilidad

##### Criterios de Aceptación

- [x] **CA-11.1**: Las citas se pueden guardar en formato CSV
- [x] **CA-11.2**: Las citas se pueden cargar desde un archivo CSV
- [x] **CA-11.3**: El formato CSV incluye: DNI paciente, DNI médico, número sala, fecha/hora, costo, estado, observaciones
- [x] **CA-11.4**: Las comas en observaciones se escapan (reemplazan por ";")
- [x] **CA-11.5**: La fecha/hora se serializa en formato ISO 8601
- [x] **CA-11.6**: El costo se serializa con 2 decimales
- [x] **CA-11.7**: Se valida que las entidades referenciadas existan al cargar

##### Reglas de Negocio

- **RN-11.1**: El formato CSV es: `DNI_Paciente,DNI_Medico,Numero_Sala,FechaHora,Costo,Estado,Observaciones`
- **RN-11.2**: La codificación del archivo es UTF-8
- **RN-11.3**: Las comas en observaciones se reemplazan por ";" para evitar conflictos
- **RN-11.4**: Las fechas usan formato ISO 8601 (YYYY-MM-DDTHH:MM:SS)
- **RN-11.5**: Al cargar, se requieren mapeos de pacientes, médicos y salas por DNI/número
- **RN-11.6**: Si una entidad referenciada no existe, se aborta la carga lanzando `CitaException` (se imprime la línea problemática antes de relanzar)

##### Ejemplos de Uso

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

##### Formato CSV

**Ejemplo de archivo `citas_hospital.csv`:**

```csv
11111111,12345678,CARD-101,2025-10-01T10:00:00,150000.00,COMPLETADA,Paciente con antecedentes de hipertensión
22222222,23456789,PED-201,2025-10-02T14:30:00,80000.00,EN_CURSO,Control de rutina - vacunas
33333333,34567890,TRAUMA-301,2025-10-03T09:15:00,120000.00,PROGRAMADA,Seguimiento post-fractura
```

##### Serialización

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

##### Tareas Técnicas

- [x] Implementar método `to_csv_string()` en clase Cita
- [x] Implementar método `guardar_citas()` en CitaManager
- [x] Implementar método `cargar_citas()` en CitaManager
- [x] Usar `with open()` para manejo seguro de archivos
- [x] Usar codificación UTF-8
- [x] Escapar comas en observaciones
- [x] Parsear fechas ISO 8601 con `datetime.fromisoformat()`
- [x] Parsear Decimal para costos
- [x] Validar existencia de entidades al cargar

##### Clases Relacionadas

- `Cita` (implementa serialización)
- `CitaManager` (implementa guardado/carga)
- `Paciente`, `Medico`, `Sala` (entidades referenciadas)
- `EstadoCita` (serializado como nombre)

##### Prioridad

🟡 **MEDIA** - Necesaria para persistencia

##### Estimación

**8 Story Points**

---

### 📊 Matriz de Trazabilidad

#### Historias de Usuario → Clases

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

#### Historias de Usuario → Reglas de Negocio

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

#### Épicas → Historias

| Épica | Historias | Story Points |
|-------|-----------|--------------|
| Estructura Organizativa | HU-01, HU-02, HU-06 | 16 |
| Personal y Pacientes | HU-03, HU-04, HU-05 | 16 |
| Sistema de Citas | HU-07, HU-08, HU-09, HU-12 | 29 |
| Consultas y Persistencia | HU-10, HU-11 | 16 |
| **TOTAL** | **12 historias** | **77 SP** |

---

### 📚 Glosario de Términos

#### Términos de Dominio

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

#### Términos Técnicos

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

#### Abreviaciones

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

### ⚖️ Reglas de Negocio Globales

#### Validaciones de Datos

| Regla | Campo | Validación | Ejemplo Válido | Ejemplo Inválido |
|-------|-------|------------|----------------|------------------|
| RN-G01 | DNI | 7-8 dígitos numéricos | "12345678" | "123" |
| RN-G02 | Matrícula | `MP-\d{4,6}` | "MP-12345" | "M-123" |
| RN-G03 | Strings | No vacíos después de trim | "Hospital" | "   " |
| RN-G04 | Fechas | No nulas | `date(2025, 1, 1)` | `None` |
| RN-G05 | Números | Positivos | `150000.00` | `-100` |

#### Relaciones Bidireccionales

| Relación | Entidad A | Entidad B | Método A | Método B |
|----------|-----------|-----------|----------|----------|
| Hospital-Departamento | Hospital | Departamento | `agregar_departamento()` | `set_hospital()` |
| Hospital-Paciente | Hospital | Paciente | `agregar_paciente()` | `set_hospital()` |
| Departamento-Medico | Departamento | Medico | `agregar_medico()` | `set_departamento()` |
| Departamento-Sala | Departamento | Sala | `agregar_sala()` | `set_departamento()` |
| Paciente-HistoriaClinica | Paciente | HistoriaClinica | Auto-creación | Constructor |

#### Inmutabilidad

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

### 📈 Métricas del Proyecto

#### Cobertura de Historias

- **Total de Historias**: 12
- **Historias Implementadas**: 12 (100%)
- **Total de Story Points**: 77
- **Story Points Completados**: 77 (100%)

#### Distribución por Épica

| Épica | Historias | % del Total | Story Points | % SP |
|-------|-----------|-------------|--------------|------|
| Estructura Organizativa | 3 | 25% | 16 | 21% |
| Personal y Pacientes | 3 | 25% | 16 | 21% |
| Sistema de Citas | 4 | 33% | 29 | 38% |
| Consultas y Persistencia | 2 | 17% | 16 | 21% |

#### Distribución por Prioridad

| Prioridad | Cantidad | Historias |
|-----------|----------|-----------|
| 🔴 CRÍTICA | 2 | HU-07, HU-08 |
| 🔴 ALTA | 5 | HU-01, HU-02, HU-03, HU-04, HU-10 |
| 🟡 MEDIA | 5 | HU-05, HU-06, HU-09, HU-11, HU-12 |

#### Reglas de Negocio

- **Total de Reglas**: 60+
- **Reglas por Historia**: Promedio 5
- **Validaciones Automáticas**: 15+

---

### ✅ Estado de Implementación

#### Resumen Ejecutivo

| Métrica | Valor | Estado |
|---------|-------|--------|
| Historias Completadas | 12/12 | ✅ 100% |
| Criterios de Aceptación | 76/76 | ✅ 100% |
| Reglas de Negocio | 60/60 | ✅ 100% |
| Clases Implementadas | 15 | ✅ Completo |
| Enums Implementados | 3 | ✅ Completo |
| Pruebas Automáticas | 52 tests (pytest) | ✅ Verde |
| Persistencia CSV | Implementada | ✅ Funcional |

#### Checklist de Funcionalidades

##### Estructura Organizativa
- [x] HU-01: Gestión de Hospital
- [x] HU-02: Gestión de Departamentos
- [x] HU-06: Gestión de Salas

##### Personal y Pacientes
- [x] HU-03: Registro de Médicos
- [x] HU-04: Registro de Pacientes
- [x] HU-05: Historia Clínica

##### Sistema de Citas
- [x] HU-07: Programación de Citas
- [x] HU-08: Validación de Disponibilidad
- [x] HU-09: Validación de Especialidades
- [x] HU-12: Gestión de Estados

##### Consultas y Persistencia
- [x] HU-10: Consulta de Citas
- [x] HU-11: Persistencia de Datos

---

### 🎯 Criterios de Éxito del Proyecto

#### Funcionales
- ✅ Todas las historias de usuario implementadas
- ✅ Todas las validaciones de negocio funcionando
- ✅ Persistencia CSV operacional
- ✅ Consultas optimizadas (O(1))

#### No Funcionales
- ✅ Código documentado con docstrings
- ✅ Type hints en todas las funciones
- ✅ Patrones de diseño aplicados correctamente
- ✅ Thread-safety implementado
- ✅ Validación automática con Pydantic 2.x
- ✅ Dependencias mínimas (solo Pydantic + stdlib)

#### Calidad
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


---

<a id="parte-casos"></a>

## 🎬 Casos de Uso — Sistema de Gestión Hospitalaria

**Proyecto**: Sistema de Gestión Hospitalaria
**Versión**: 2.0 · **Fecha**: 2026

Este documento describe los **casos de uso (CU)** del sistema: quién hace qué, el flujo paso a paso, y qué ocurre cuando algo sale mal (flujos alternativos). Cada caso está mapeado a las historias de usuario ([`HISTORIAS_USUARIO.md`](#parte-historias)) y a las reglas de negocio ([`REGLAS_NEGOCIO.md`](#parte-reglas)).

> **Nota importante:** el sistema **no tiene interfaz gráfica ni CLI**. Los actores interactúan a través de la **API de las clases** (entidades + `CitaManager`), tal como lo demuestra `python_hospital/main.py`. Por eso los flujos se describen como secuencias de operaciones/llamadas a métodos, no como pantallas.

---

### 👥 Actores

| Actor | Rol | Casos de uso |
|-------|-----|--------------|
| **Administrador del sistema** | Configura la estructura del hospital (hospital, departamentos, salas) | CU-01 |
| **Administrador de personal** | Registra y asigna médicos | CU-02 |
| **Recepcionista** | Registra pacientes y programa/consulta citas | CU-03, CU-05, CU-07 |
| **Personal médico (Médico)** | Mantiene historias clínicas y actualiza el estado de las citas | CU-04, CU-06 |
| **Operador de datos** | Persiste y recupera la información (CSV) | CU-08, CU-09 |
| **Sistema** *(actor de apoyo)* | Auto-genera historias clínicas, valida reglas, mantiene índices | — |

---

### 🗺️ Diagrama de casos de uso

```mermaid
graph LR
    Admin["👤 Administrador<br/>del sistema"]
    Personal["👤 Administrador<br/>de personal"]
    Recep["👤 Recepcionista"]
    Medico["👤 Médico"]
    Datos["👤 Operador<br/>de datos"]

    subgraph Sistema de Gestión Hospitalaria
        CU01["CU-01 Configurar hospital"]
        CU02["CU-02 Registrar médico"]
        CU03["CU-03 Registrar paciente"]
        CU04["CU-04 Gestionar historia clínica"]
        CU05["CU-05 Programar cita"]
        CU06["CU-06 Cambiar estado de cita"]
        CU07["CU-07 Consultar citas"]
        CU08["CU-08 Guardar citas (CSV)"]
        CU09["CU-09 Cargar citas (CSV)"]
    end

    Admin --> CU01
    Personal --> CU02
    Recep --> CU03
    Recep --> CU05
    Recep --> CU07
    Medico --> CU04
    Medico --> CU06
    Datos --> CU08
    Datos --> CU09
    CU03 -.->|incluye| CU04
    CU05 -.->|requiere| CU02
    CU05 -.->|requiere| CU03
```

---

### 📋 Resumen de casos de uso

| CU | Nombre | Actor principal | HU | Operación clave |
|----|--------|-----------------|----|-----------------|
| CU-01 | Configurar hospital | Administrador del sistema | HU-01, HU-02, HU-06 | `Hospital`, `agregar_departamento`, `crear_sala` |
| CU-02 | Registrar médico | Administrador de personal | HU-03 | `Medico`, `Departamento.agregar_medico` |
| CU-03 | Registrar paciente | Recepcionista | HU-04, HU-05 | `Paciente`, `Hospital.agregar_paciente` |
| CU-04 | Gestionar historia clínica | Médico | HU-05 | `agregar_diagnostico/tratamiento/alergia` |
| CU-05 | Programar cita | Recepcionista | HU-07, HU-08, HU-09 | `CitaManager.programar_cita` |
| CU-06 | Cambiar estado de cita | Médico | HU-12 | `Cita.set_estado` |
| CU-07 | Consultar citas | Recepcionista | HU-10 | `get_citas_por_paciente/medico/sala` |
| CU-08 | Guardar citas (CSV) | Operador de datos | HU-11 | `CitaManager.guardar_citas` |
| CU-09 | Cargar citas (CSV) | Operador de datos | HU-11 | `CitaManager.cargar_citas` |

---

### CU-01 · Configurar el hospital

- **Actor principal:** Administrador del sistema
- **Historias:** HU-01, HU-02, HU-06
- **Descripción:** Crear el hospital y armar su estructura organizativa (departamentos por especialidad y salas).
- **Precondiciones:** Ninguna.

**Flujo principal**
1. El administrador crea un `Hospital(nombre, direccion, telefono)`.
2. Crea uno o más `Departamento(nombre, especialidad)` y los agrega con `hospital.agregar_departamento(depto)` (setea la relación bidireccional).
3. Por cada departamento, crea salas con `depto.crear_sala(numero, tipo)`.

**Flujos alternativos / excepciones**
- **A1 — Campo obligatorio vacío** (nombre/dirección/teléfono): `ValidationError` (RN-01.1/.2/.3).
- **A2 — Nombre de departamento duplicado:** `ValueError` (RN-02.4).
- **A3 — Número de sala duplicado en el departamento:** `ValueError` (RN-06.5).

**Postcondiciones:** El hospital tiene departamentos y salas vinculados bidireccionalmente. Se puede verificar la operatividad con `hospital.esta_operativo()` (RN-01.4).

---

### CU-02 · Registrar médico

- **Actor principal:** Administrador de personal
- **Historias:** HU-03
- **Descripción:** Dar de alta un médico y asignarlo a un departamento de su especialidad.
- **Precondiciones:** Existe el departamento destino (CU-01).

**Flujo principal**
1. Crea `Matricula(numero="MP-NNNNNN")`.
2. Crea `Medico(nombre, apellido, dni, fecha_nacimiento, tipo_sangre, matricula, especialidad)`.
3. Lo asigna con `depto.agregar_medico(medico)` (setea la relación bidireccional).

**Flujos alternativos / excepciones**
- **A1 — DNI inválido** (no 7-8 dígitos): `ValidationError` (RN-03.2 / dato).
- **A2 — Matrícula con formato inválido** (≠ `MP-\d{4,6}`): `ValidationError`.
- **A3 — Especialidad incompatible con el departamento:** `ValueError` (RN-02.2/03.3).
- **A4 — DNI de médico ya existente:** `ValueError` (RN-03.1).
- **A5 — El médico ya pertenece a otro departamento:** `ValueError` (RN-03.4).

**Postcondiciones:** El médico queda registrado en el departamento; `medico.departamento` apunta al depto.

---

### CU-03 · Registrar paciente

- **Actor principal:** Recepcionista
- **Historias:** HU-04, HU-05 *(incluye la creación de la historia clínica)*
- **Descripción:** Dar de alta un paciente en el hospital. Su historia clínica se genera automáticamente.
- **Precondiciones:** Existe el hospital (CU-01).

**Flujo principal**
1. Crea `Paciente(nombre, apellido, dni, fecha_nacimiento, tipo_sangre, telefono, direccion)`.
2. El **Sistema** auto-genera la `HistoriaClinica` con número `HC-{DNI}-{AÑO}` (RN-04.4).
3. La recepcionista registra al paciente con `hospital.agregar_paciente(paciente)`.

**Flujos alternativos / excepciones**
- **A1 — DNI inválido:** `ValidationError`.
- **A2 — Teléfono o dirección vacíos** (son obligatorios): `ValidationError` (RN-04.2).
- **A3 — DNI de paciente ya existente:** `ValueError` (RN-04.1).
- **A4 — El paciente ya está en otro hospital:** `ValueError` (RN-04.3).

**Postcondiciones:** El paciente queda registrado con su historia clínica accesible vía `paciente.get_historia_clinica()`.

---

### CU-04 · Gestionar historia clínica

- **Actor principal:** Médico
- **Historias:** HU-05
- **Descripción:** Registrar diagnósticos, tratamientos y alergias del paciente. Sólo se agregan; no se eliminan.
- **Precondiciones:** El paciente existe (CU-03) y tiene historia clínica.

**Flujo principal**
1. Obtiene la historia: `hc = paciente.get_historia_clinica()`.
2. Agrega registros: `hc.agregar_diagnostico(...)`, `hc.agregar_tratamiento(...)`, `hc.agregar_alergia(...)`.
3. Consulta con `hc.get_diagnosticos()`, `hc.get_tratamientos()`, `hc.get_alergias()` (copias defensivas).

**Flujos alternativos / excepciones**
- **A1 — Registro vacío o sólo espacios:** `ValueError` (RN-05.4).

**Postcondiciones:** Los registros quedan agregados a las listas correspondientes (sólo crecen — RN-05.4). El `numero_historia` es inmutable (RN-05.2).

---

### CU-05 · Programar cita

- **Actor principal:** Recepcionista
- **Historias:** HU-07, HU-08, HU-09
- **Descripción:** Crear una cita que vincula paciente, médico, sala, fecha/hora y costo, aplicando todas las validaciones de negocio.
- **Precondiciones:** El paciente está registrado (CU-03); el médico está asignado a un departamento (CU-02); la sala pertenece a ese departamento (misma especialidad).

**Flujo principal**
1. La recepcionista llama `cita_manager.programar_cita(paciente, medico, sala, fecha_hora, costo, observaciones="")`.
2. El Sistema valida, **en orden**, bajo un `Lock` (thread-safe):
   1. Argumentos no nulos (RN-07.5).
   2. Fecha futura (RN-07.1) y costo > 0 (RN-07.2).
   3. Disponibilidad del médico — ≥2 h de otras citas suyas (RN-08.1).
   4. Disponibilidad de la sala — ≥2 h de otras citas en ella (RN-08.2).
   5. Especialidad del médico = especialidad del departamento de la sala (RN-09.1).
3. Crea la `Cita` con estado inicial `PROGRAMADA` (RN-07.3).
4. La indexa en los 3 índices y actualiza las relaciones bidireccionales (`paciente/medico/sala.add_cita`).
5. Devuelve la `Cita`.

**Flujos alternativos / excepciones** (la cita NO se crea — RN-08.5)
- **A1 — Paciente/médico/sala nulos:** `ValueError`.
- **A2 — Fecha en el pasado:** `CitaException("No se puede programar una cita en el pasado.")`.
- **A3 — Costo ≤ 0:** `CitaException("El costo debe ser mayor que cero.")`.
- **A4 — Médico no disponible (< 2 h):** `CitaException("El médico no está disponible…")`.
- **A5 — Sala no disponible (< 2 h):** `CitaException("La sala no está disponible…")`.
- **A6 — Especialidad incompatible:** `CitaException("La especialidad del médico (…) no coincide…")`.

**Postcondiciones:** La cita queda registrada y consultable por paciente, médico y sala (CU-07).

---

### CU-06 · Cambiar estado de una cita

- **Actor principal:** Médico
- **Historias:** HU-12
- **Descripción:** Actualizar el estado de la cita a lo largo de su ciclo de vida.
- **Precondiciones:** La cita existe (CU-05).

**Flujo principal**
1. El médico llama `cita.set_estado(EstadoCita.EN_CURSO)` (y luego `COMPLETADA`, `CANCELADA` o `NO_ASISTIO`).
2. El Sistema revalida el tipo (`validate_assignment=True`) y actualiza el estado.

**Flujos alternativos / excepciones**
- **A1 — Valor que no es `EstadoCita`:** `ValueError` (RN-12.2).

**Postcondiciones:** El estado queda actualizado. No hay restricciones de transición (RN-12.3); el cambio se reflejará al persistir (CU-08).

---

### CU-07 · Consultar citas

- **Actor principal:** Recepcionista
- **Historias:** HU-10
- **Descripción:** Obtener citas filtradas por entidad, de forma eficiente (O(1)).
- **Precondiciones:** Existe el `CitaManager` con citas programadas.

**Flujo principal**
1. `cita_manager.get_citas_por_paciente(paciente)` / `get_citas_por_medico(medico)` / `get_citas_por_sala(sala)`.
2. Para todas las citas del sistema: atributo `cita_manager.citas`.

**Flujos alternativos**
- **A1 — La entidad no tiene citas:** devuelve **lista vacía** (RN-10.4), no error.

**Postcondiciones:** Se devuelven **copias** de las listas (RN-10.3); modificarlas no afecta el estado interno.

---

### CU-08 · Guardar citas en CSV

- **Actor principal:** Operador de datos
- **Historias:** HU-11
- **Descripción:** Persistir todas las citas en un archivo CSV.
- **Precondiciones:** El `CitaManager` tiene citas.

**Flujo principal**
1. `cita_manager.guardar_citas("citas_hospital.csv")`.
2. El Sistema serializa cada cita con `to_csv_string()` (UTF-8, fechas ISO 8601, comas de observaciones → `;`).

**Flujos alternativos / excepciones**
- **A1 — Error de escritura (E/S):** se propaga `IOError`/`OSError`.

**Postcondiciones:** El archivo contiene una línea por cita con el formato `DNI_Paciente,DNI_Medico,Numero_Sala,FechaHora,Costo,Estado,Observaciones` (RN-11.1).

---

### CU-09 · Cargar citas desde CSV

- **Actor principal:** Operador de datos
- **Historias:** HU-11
- **Descripción:** Reconstruir las citas desde un CSV, re-vinculando las entidades por DNI/número.
- **Precondiciones:** Existe el archivo; se dispone de los mapas de resolución (`{dni: paciente}`, `{dni: medico}`, `{numero: sala}`).

**Flujo principal**
1. `cita_manager.cargar_citas(filename, pacientes, medicos, salas)`.
2. El Sistema **vacía el estado actual**, lee cada línea, resuelve referencias con los mapas y reconstruye los índices.
3. La operación **no retorna** valor; el resultado se consulta con `cita_manager.citas` (CU-07).

**Flujos alternativos / excepciones**
- **A1 — Línea con formato inválido** (≠ 7 campos): `CitaException` (aborta).
- **A2 — Entidad referenciada inexistente** (paciente/médico/sala no está en los mapas): se imprime la línea y se **aborta** con `CitaException` (RN-11.6).

**Postcondiciones:** Si tuvo éxito, el `CitaManager` contiene exactamente las citas del archivo (el estado previo fue descartado).

---

### Trazabilidad CU → HU → RN

| CU | Historias | Reglas clave |
|----|-----------|--------------|
| CU-01 | HU-01, HU-02, HU-06 | RN-01.1/.2/.3/.4, RN-02.4, RN-06.5 |
| CU-02 | HU-03 | RN-03.1/.2/.3/.4 |
| CU-03 | HU-04, HU-05 | RN-04.1/.2/.3/.4 |
| CU-04 | HU-05 | RN-05.2/.4 |
| CU-05 | HU-07, HU-08, HU-09 | RN-07.1/.2/.5, RN-08.1/.2, RN-09.1 |
| CU-06 | HU-12 | RN-12.1/.2/.3 |
| CU-07 | HU-10 | RN-10.3/.4 |
| CU-08 | HU-11 | RN-11.1/.2/.3/.4 |
| CU-09 | HU-11 | RN-11.5/.6 |

---

*Casos de uso derivados de la API real (`python_hospital/`) y verificados contra la suite `tests/`. El recorrido completo CU-01 → CU-09 está demostrado de punta a punta en `python_hospital/main.py`.*



---

<a id="parte-reglas"></a>

## 📐 Reglas de Negocio — Sistema de Gestión Hospitalaria

**Proyecto**: Sistema de Gestión Hospitalaria
**Versión**: 2.0 · **Fecha**: 2026
**Alcance**: Este documento consolida TODAS las reglas de negocio (`RN-XX.X`) del sistema y, para cada una, indica **dónde y cómo se aplica en el código** y **qué excepción lanza**. Es la fuente de verdad operativa: refleja lo que el código realmente hace, no intenciones.

> Las historias de usuario completas (con criterios de aceptación y ejemplos) están en [`HISTORIAS_USUARIO.md`](#parte-historias). Acá están sólo las reglas, en seco.

---

### Cómo se aplican las reglas (3 capas)

El sistema valida en tres niveles distintos, cada uno con su tipo de error:

| Capa | Dónde | Mecanismo | Excepción |
|------|-------|-----------|-----------|
| **Modelo** | Entidades Pydantic (`entidades/`) | `Field(...)`, `@field_validator`, `@model_validator`, `Field(frozen=True)` | `pydantic.ValidationError` |
| **Entidad** | Métodos de las entidades (`agregar_medico`, `crear_sala`, `agregar_paciente`, …) | Chequeos explícitos en el método | `ValueError` |
| **Servicio** | `CitaManager` (lógica de negocio de citas) | Validaciones en `programar_cita` / `cargar_citas` | `CitaException` |

#### Estado de cada regla

- 🟢 **Automática** — el código la impone; violarla lanza una excepción.
- 🔵 **Consultable** — invariante expuesto vía método (p. ej. `esta_operativo()`); no bloquea la construcción incremental, pero permite verificar el estado.
- ⚪ **Por convención** — no hay un setter/método que la viole (no se expone forma de romperla), pero no hay un chequeo activo que la imponga.

---

### Validaciones de datos (transversales)

Aplican a toda entidad que tenga estos campos. Se validan **en el modelo** (al instanciar) → `ValidationError`.

| Campo | Regla | Patrón / Condición | Inmutable |
|-------|-------|--------------------|-----------|
| `dni` | 7-8 dígitos numéricos | `^\d{7,8}$` | 🟢 Sí (`Field(frozen=True)`) |
| `matricula.numero` | Formato matrícula profesional | `^MP-\d{4,6}$` | 🟢 Sí (modelo `frozen`) |
| `costo` | Mayor que cero | `> 0` (`Field(gt=0)`) | — |
| Strings obligatorios | No nulos ni vacíos tras `strip()` | `len(v.strip()) > 0` | — |

---

### Épica 1 — Estructura Organizativa

#### HU-01 · Hospital

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-01.1** | El nombre del hospital es obligatorio y no vacío | `@field_validator` en `Hospital` → `ValidationError` | 🟢 |
| **RN-01.2** | La dirección es obligatoria y no vacía | `@field_validator` en `Hospital` → `ValidationError` | 🟢 |
| **RN-01.3** | El teléfono es obligatorio y no vacío | `@field_validator` en `Hospital` → `ValidationError` | 🟢 |
| **RN-01.4** | El hospital necesita ≥1 departamento operativo para operar | `Hospital.esta_operativo()` (requiere ≥1 depto con ≥1 sala) | 🔵 |
| **RN-01.5** | Las relaciones hospital↔departamento y hospital↔paciente son bidireccionales | `agregar_departamento()` / `agregar_paciente()` setean la referencia inversa | 🟢 |

#### HU-02 · Departamento

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-02.1** | La especialidad del departamento es inmutable | `especialidad = Field(..., frozen=True)` → `ValidationError` al reasignar | 🟢 |
| **RN-02.2** | Sólo se asignan médicos con especialidad compatible | `Departamento.agregar_medico()` → `ValueError` si `medico.especialidad != self.especialidad` | 🟢 |
| **RN-02.3** | Un departamento necesita ≥1 sala para funcionar | `Departamento.esta_operativo()` (`len(salas) > 0`) | 🔵 |
| **RN-02.4** | El nombre del departamento es único dentro del hospital | `Hospital.agregar_departamento()` → `ValueError: "Ya existe un departamento con el nombre '…'"` | 🟢 |
| **RN-02.5** | Relaciones departamento↔médico y departamento↔sala bidireccionales | `agregar_medico()` / `agregar_sala()` setean la referencia inversa | 🟢 |

#### HU-06 · Sala

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-06.1** | La sala pertenece exclusivamente a un departamento | `Sala.set_departamento()` (asignada al crearse vía `crear_sala`) | ⚪ |
| **RN-06.2** | El número de sala es inmutable | `numero = Field(..., frozen=True)` → `ValidationError` | 🟢 |
| **RN-06.3** | El tipo de sala es descriptivo (no afecta funcionalidad) | Campo libre `tipo` (mutable) | — |
| **RN-06.4** | Una sala puede tener múltiples citas (en horarios distintos) | `Sala.add_cita()` acumula | — |
| **RN-06.5** | Dos salas pueden compartir tipo pero no número (único en el depto) | `Departamento.crear_sala()` → `ValueError: "Ya existe una sala con el número '…'"` | 🟢 |

---

### Épica 2 — Personal y Pacientes

#### HU-03 · Médico

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-03.1** | El DNI del médico es único en el sistema | `Departamento.agregar_medico()` → `ValueError: "Ya existe un médico registrado con DNI '…'"` (alcance hospital si el depto ya tiene hospital; si no, el depto) | 🟢 |
| **RN-03.2** | La matrícula sigue el formato `MP-\d{4,6}` | `@field_validator` en `Matricula` → `ValidationError` | 🟢 |
| **RN-03.3** | La especialidad del médico coincide con la del departamento | `agregar_medico()` (`ValueError`) y `programar_cita()` (`CitaException`, ver RN-09.1) | 🟢 |
| **RN-03.4** | Un médico pertenece a un solo departamento a la vez | `agregar_medico()` → `ValueError: "El médico ya pertenece a otro departamento"` | 🟢 |
| **RN-03.5** | La matrícula profesional es inmutable | `Matricula` es modelo `frozen` → `ValidationError` | 🟢 |
| **RN-03.6** | El médico hereda las validaciones de `Persona` | Herencia de `Persona(BaseModel, ABC)` (DNI, nombre, etc.) | 🟢 |

#### HU-04 · Paciente

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-04.1** | El DNI del paciente es único en el sistema | `Hospital.agregar_paciente()` → `ValueError: "Ya existe un paciente registrado con DNI '…'"` | 🟢 |
| **RN-04.2** | Teléfono y dirección son **obligatorios** y no vacíos | `Field(..., min_length=1)` + `@field_validator` → `ValidationError` | 🟢 |
| **RN-04.3** | Un paciente está registrado en un solo hospital a la vez | `agregar_paciente()` → `ValueError: "El paciente ya está registrado en otro hospital"` | 🟢 |
| **RN-04.4** | La historia clínica se auto-genera con formato `HC-{DNI}-{AÑO}` | `@model_validator(mode='after')` en `Paciente` | 🟢 |
| **RN-04.5** | El paciente hereda las validaciones de `Persona` | Herencia de `Persona` | 🟢 |

#### HU-05 · Historia Clínica

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-05.1** | El número sigue el formato `HC-{DNI}-{AÑO}` | Generado por `HistoriaClinica.generar_numero_historia()`; el validador exige prefijo `HC-` → `ValueError` | 🟢 (parcial: valida prefijo) |
| **RN-05.2** | El número de historia es inmutable | `numero_historia = Field(..., frozen=True)` → `ValidationError` | 🟢 |
| **RN-05.3** | Una historia pertenece exclusivamente a un paciente | Asignada en la auto-creación (`paciente=self`) | ⚪ |
| **RN-05.4** | Sólo se agregan registros (no se eliminan); cada registro no vacío | `agregar_diagnostico/tratamiento/alergia()` → `ValueError` si vacío. No existen métodos de borrado | 🟢 (alta) / ⚪ (no-borrado) |
| **RN-05.5** | La fecha de creación se registra automáticamente | `fecha_creacion = Field(default_factory=datetime.now)` | 🟢 |

---

### Épica 3 — Sistema de Citas

#### HU-07 · Programación de Citas

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-07.1** | La fecha/hora debe ser estrictamente futura | `CitaManager._validar_cita()` → `CitaException: "No se puede programar una cita en el pasado."` | 🟢 |
| **RN-07.2** | El costo debe ser > 0 (tipo `Decimal`) | `_validar_cita()` → `CitaException: "El costo debe ser mayor que cero."` + `Cita.costo = Field(gt=0)` (`ValidationError`) | 🟢 |
| **RN-07.3** | El estado inicial de toda cita es `PROGRAMADA` | `Cita.estado = EstadoCita.PROGRAMADA` (default) | 🟢 |
| **RN-07.4** | Las observaciones son opcionales | `Cita.observaciones = ""` (default); parámetro opcional en `programar_cita(...)` | — |
| **RN-07.5** | Una cita vincula exactamente un paciente, un médico y una sala (no nulos) | `programar_cita()` → `ValueError` si `paciente`/`medico`/`sala` es `None` | 🟢 |

#### HU-08 · Validación de Disponibilidad

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-08.1** | ≥2 horas entre citas del mismo médico | `_es_medico_disponible()` → `programar_cita()` lanza `CitaException: "El médico no está disponible…"` | 🟢 |
| **RN-08.2** | ≥2 horas entre citas en la misma sala | `_es_sala_disponible()` → `programar_cita()` lanza `CitaException: "La sala no está disponible…"` | 🟢 |
| **RN-08.3** | La validación usa el valor absoluto de la diferencia | `abs((existente.fecha_hora - fecha_hora).total_seconds())` | 🟢 |
| **RN-08.4** | La diferencia se calcula en segundos y se convierte a horas | `… / 3600`, se compara `< 2` | 🟢 |
| **RN-08.5** | Si hay conflicto, la cita no se programa y se lanza excepción | `programar_cita()` aborta antes de crear la `Cita` | 🟢 |

#### HU-09 · Validación de Especialidades

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-09.1** | La especialidad del médico debe igualar la del departamento de la sala | `programar_cita()` → `CitaException: "La especialidad del médico (…) no coincide con el departamento de la sala (…)"` | 🟢 |
| **RN-09.2/.3/.4** | Casos particulares (cardiólogo→cardiología, etc.) — son instancias de RN-09.1 | Cubiertos por la comparación de enums `EspecialidadMedica` | 🟢 |

#### HU-12 · Estados de Cita

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-12.1** | Toda cita nueva tiene estado `PROGRAMADA` por defecto | Default del campo `estado` (= RN-07.3) | 🟢 |
| **RN-12.2** | Estados posibles: `PROGRAMADA`, `EN_CURSO`, `COMPLETADA`, `CANCELADA`, `NO_ASISTIO` | Enum `EstadoCita` (5 miembros); `set_estado()` valida el tipo → `ValueError` si no es `EstadoCita` | 🟢 |
| **RN-12.3** | No hay restricciones de transición entre estados (sistema simple) | `set_estado()` acepta cualquier `EstadoCita` | ⚪ (intencional) |

---

### Épica 4 — Consultas y Persistencia

#### HU-10 · Consulta de Citas

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-10.1** | Las consultas usan índices hash (lookup O(1); la copia defensiva devuelta es O(k)) | 3 `dict` en `CitaManager` | 🟢 |
| **RN-10.2** | Se mantienen 3 índices: por paciente, por médico, por sala | `citas_por_paciente`, `citas_por_medico`, `citas_por_sala` | 🟢 |
| **RN-10.3** | Las listas retornadas son copias defensivas | `get_citas_por_*()` retornan `.copy()` | 🟢 |
| **RN-10.4** | Si no hay citas para una entidad, se retorna lista vacía | `.get(entidad, []).copy()` | 🟢 |
| **RN-10.5** | Los índices se actualizan automáticamente al programar | `programar_cita()` actualiza los 3 índices | 🟢 |

> Para todas las citas del sistema se usa el atributo público `cita_manager.citas` (no hay método dedicado).

#### HU-11 · Persistencia CSV

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-11.1** | Formato: `DNI_Paciente,DNI_Medico,Numero_Sala,FechaHora,Costo,Estado,Observaciones` | `Cita.to_csv_string()` / `from_csv_string()` | 🟢 |
| **RN-11.2** | Codificación UTF-8 | `open(..., encoding='utf-8')` | 🟢 |
| **RN-11.3** | Las comas en observaciones se reemplazan por `;` | `observaciones.replace(',', ';')` al guardar; inverso al cargar | 🟢 |
| **RN-11.4** | Fechas en ISO 8601 | `fecha_hora.isoformat()` / `datetime.fromisoformat()` | 🟢 |
| **RN-11.5** | Al cargar se requieren mapas de resolución (paciente/médico/sala por DNI/número) | Parámetros de `cargar_citas(filename, pacientes, medicos, salas)` | 🟢 |
| **RN-11.6** | Si una entidad referenciada no existe, **se aborta la carga** lanzando `CitaException` | `cargar_citas()` imprime la línea y relanza `CitaException` (no continúa) | 🟢 |

---

### Inmutabilidad — resumen

Sólo estos campos son **realmente inmutables** (reasignarlos lanza `ValidationError`):

| Entidad | Campo inmutable | Mecanismo |
|---------|-----------------|-----------|
| `Persona` (Médico/Paciente) | `dni` | `Field(frozen=True)` |
| `Departamento` | `especialidad` | `Field(frozen=True)` |
| `Sala` | `numero` | `Field(frozen=True)` |
| `HistoriaClinica` | `numero_historia` | `Field(frozen=True)` |
| `Matricula` | `numero` | Modelo completo `ConfigDict(frozen=True)` |

El resto de los campos son mutables, pero la mutación **revalida** (`validate_assignment=True`).

---

### Tipos de excepción

| Excepción | Origen | Se usa para |
|-----------|--------|-------------|
| `pydantic.ValidationError` | Capa de modelo | Formato/tipo de datos inválido, campo obligatorio vacío, reasignar un campo inmutable |
| `ValueError` | Capa de entidad | Argumentos nulos, duplicados (DNI, nombre de depto, número de sala), relaciones exclusivas violadas, registros de historia vacíos |
| `CitaException` | Capa de servicio (`servicio/cita_exception.py`) | Reglas de negocio de citas: fecha pasada, costo ≤ 0, disponibilidad, especialidad incompatible, error al cargar CSV |

---

*Reglas verificadas contra el código y cubiertas por la suite `tests/` (52 tests). Para el detalle de implementación, ver el código en `python_hospital/` y la guía técnica en [`CLAUDE.md`](CLAUDE.md).*



---

<a id="parte-diagrama"></a>

## 🧩 Diagrama de Clases (UML) — Sistema de Gestión Hospitalaria

**Versión**: 2.0 · **Fecha**: 2026

Diagrama de clases completo del sistema, derivado del código en `python_hospital/` (capa de dominio `entidades/` + capa de servicio `servicio/`). Refleja entidades Pydantic, enums, la interfaz `CitaService` y su implementación `CitaManager`, con herencia, composición/agregación y asociaciones.

> Convenciones: `+` público · `-` privado · `🔒` campo inmutable (`Field(frozen=True)`). Las relaciones de citas son **bidireccionales** (cada entidad mantiene su lista `citas`).

```mermaid
classDiagram
    direction TB

    %% ===================== DOMINIO: PERSONAS =====================
    class Persona {
        <<abstract>>
        +str nombre
        +str apellido
        +str dni 🔒
        +date fecha_nacimiento
        +TipoSangre tipo_sangre
        +nombre_completo() str
        +edad() int
    }

    class Medico {
        +Matricula matricula
        +EspecialidadMedica especialidad
        +Departamento departamento
        +List~Cita~ citas
        +set_departamento(departamento)
        +add_cita(cita)
        +get_citas() List~Cita~
        +__hash__() int
        +__eq__(other) bool
    }

    class Paciente {
        +str telefono
        +str direccion
        +HistoriaClinica historia_clinica
        +Hospital hospital
        +List~Cita~ citas
        +set_hospital(hospital)
        +add_cita(cita)
        +get_citas() List~Cita~
        +get_historia_clinica() HistoriaClinica
        +__hash__() int
        +__eq__(other) bool
    }

    class Matricula {
        <<frozen>>
        +str numero 🔒
        +__hash__() int
        +__eq__(other) bool
    }

    class HistoriaClinica {
        +str numero_historia 🔒
        +Paciente paciente
        +datetime fecha_creacion
        +List~str~ diagnosticos
        +List~str~ tratamientos
        +List~str~ alergias
        +agregar_diagnostico(diagnostico)
        +agregar_tratamiento(tratamiento)
        +agregar_alergia(alergia)
        +get_diagnosticos() List~str~
        +get_tratamientos() List~str~
        +get_alergias() List~str~
        +generar_numero_historia(dni) str
    }

    %% ===================== DOMINIO: ESTRUCTURA =====================
    class Hospital {
        +str nombre
        +str direccion
        +str telefono
        +List~Departamento~ departamentos
        +List~Paciente~ pacientes
        +agregar_departamento(departamento)
        +agregar_paciente(paciente)
        +get_departamentos() List~Departamento~
        +get_pacientes() List~Paciente~
        +esta_operativo() bool
    }

    class Departamento {
        +str nombre
        +EspecialidadMedica especialidad 🔒
        +Hospital hospital
        +List~Medico~ medicos
        +List~Sala~ salas
        +set_hospital(hospital)
        +agregar_medico(medico)
        +crear_sala(numero, tipo) Sala
        +agregar_sala(sala)
        +get_medicos() List~Medico~
        +get_salas() List~Sala~
        +esta_operativo() bool
    }

    class Sala {
        +str numero 🔒
        +str tipo
        +Departamento departamento
        +List~Cita~ citas
        +set_departamento(departamento)
        +add_cita(cita)
        +get_citas() List~Cita~
        +get_departamento() Departamento
        +__hash__() int
        +__eq__(other) bool
    }

    %% ===================== DOMINIO: CITA =====================
    class Cita {
        +Paciente paciente
        +Medico medico
        +Sala sala
        +datetime fecha_hora
        +Decimal costo
        +EstadoCita estado
        +str observaciones
        +set_estado(estado)
        +set_observaciones(observaciones)
        +to_csv_string() str
        +from_csv_string(csv, pacientes, medicos, salas) Cita
    }

    %% ===================== ENUMERACIONES =====================
    class TipoSangre {
        <<enumeration>>
        A_POSITIVO
        A_NEGATIVO
        B_POSITIVO
        B_NEGATIVO
        AB_POSITIVO
        AB_NEGATIVO
        O_POSITIVO
        O_NEGATIVO
        +codigo str
        +get_descripcion() str
    }

    class EspecialidadMedica {
        <<enumeration>>
        CARDIOLOGIA
        NEUROLOGIA
        PEDIATRIA
        TRAUMATOLOGIA
        GINECOLOGIA
        UROLOGIA
        OFTALMOLOGIA
        DERMATOLOGIA
        PSIQUIATRIA
        MEDICINA_GENERAL
        CIRUGIA_GENERAL
        ANESTESIOLOGIA
        +codigo str
        +get_descripcion() str
    }

    class EstadoCita {
        <<enumeration>>
        PROGRAMADA
        EN_CURSO
        COMPLETADA
        CANCELADA
        NO_ASISTIO
        +codigo str
        +get_descripcion() str
    }

    %% ===================== SERVICIO =====================
    class CitaService {
        <<interface>>
        +programar_cita(paciente, medico, sala, fecha_hora, costo, observaciones) Cita
        +get_citas_por_paciente(paciente) List~Cita~
        +get_citas_por_medico(medico) List~Cita~
        +get_citas_por_sala(sala) List~Cita~
        +guardar_citas(filename)
        +cargar_citas(filename, pacientes, medicos, salas)
    }

    class CitaManager {
        +List~Cita~ citas
        +Dict citas_por_paciente
        +Dict citas_por_medico
        +Dict citas_por_sala
        -Lock _lock
        +programar_cita(paciente, medico, sala, fecha_hora, costo, observaciones) Cita
        +get_citas_por_paciente(paciente) List~Cita~
        +get_citas_por_medico(medico) List~Cita~
        +get_citas_por_sala(sala) List~Cita~
        +guardar_citas(filename)
        +cargar_citas(filename, pacientes, medicos, salas)
        -_validar_cita(fecha_hora, costo)
        -_es_medico_disponible(medico, fecha_hora) bool
        -_es_sala_disponible(sala, fecha_hora) bool
    }

    class CitaException {
        +str message
    }

    %% ===================== HERENCIA / REALIZACIÓN =====================
    Persona <|-- Medico
    Persona <|-- Paciente
    CitaService <|.. CitaManager

    %% ===================== COMPOSICIÓN / AGREGACIÓN =====================
    Hospital "1" o-- "0..*" Departamento : departamentos
    Hospital "1" o-- "0..*" Paciente : pacientes
    Departamento "1" o-- "0..*" Sala : salas
    Departamento "1" o-- "0..*" Medico : medicos
    Paciente "1" *-- "1" HistoriaClinica : historia_clinica
    Medico "1" *-- "1" Matricula : matricula

    %% ===================== ASOCIACIONES DE CITA (bidireccional) =====================
    Cita "0..*" --> "1" Paciente : paciente
    Cita "0..*" --> "1" Medico : medico
    Cita "0..*" --> "1" Sala : sala
    Paciente "1" --> "0..*" Cita : citas
    Medico "1" --> "0..*" Cita : citas
    Sala "1" --> "0..*" Cita : citas

    %% ===================== USO DE ENUMS =====================
    Persona ..> TipoSangre
    Medico ..> EspecialidadMedica
    Departamento ..> EspecialidadMedica
    Cita ..> EstadoCita

    %% ===================== SERVICIO ↔ DOMINIO =====================
    CitaManager ..> Cita : crea e indexa
    CitaManager ..> CitaException : lanza
```

---

### Leyenda

#### Estereotipos
- `<<abstract>>` — `Persona` es clase base abstracta (`BaseModel, ABC`); no se instancia directamente.
- `<<enumeration>>` — enums con comportamiento (`codigo`, `get_descripcion()`).
- `<<interface>>` — `CitaService` es un `typing.Protocol` (contrato); `CitaManager` lo realiza.
- `<<frozen>>` / `🔒` — modelo o campo inmutable vía Pydantic.

#### Campos inmutables (🔒)
| Clase | Campo | Mecanismo |
|-------|-------|-----------|
| `Persona` (Médico/Paciente) | `dni` | `Field(frozen=True)` |
| `Departamento` | `especialidad` | `Field(frozen=True)` |
| `Sala` | `numero` | `Field(frozen=True)` |
| `HistoriaClinica` | `numero_historia` | `Field(frozen=True)` |
| `Matricula` | `numero` | modelo completo `ConfigDict(frozen=True)` |

#### Tipos de relación
| Notación | Significado | Ejemplo en el sistema |
|----------|-------------|------------------------|
| `<\|--` | Herencia | `Persona` → `Medico`, `Paciente` |
| `<\|..` | Realización de interfaz | `CitaService` ← `CitaManager` |
| `*--` | Composición (el todo posee a la parte) | `Paciente` ◆ `HistoriaClinica`; `Medico` ◆ `Matricula` |
| `o--` | Agregación (referencia, ciclo de vida independiente) | `Hospital` ◇ `Departamento`/`Paciente`; `Departamento` ◇ `Sala`/`Medico` |
| `-->` | Asociación dirigida | `Cita` → `Paciente`/`Medico`/`Sala` |
| `..>` | Dependencia / uso | `CitaManager` ⇢ `Cita`, `CitaException`; entidades ⇢ enums |

#### Notas de diseño
- **Bidireccionalidad:** `Cita` referencia a paciente/médico/sala **y** cada uno mantiene su lista `citas`. La consistencia la garantizan los métodos `agregar_*` / `add_cita`.
- **Identidad y hashing:** `Medico` y `Paciente` definen `__hash__`/`__eq__` por `dni`; `Sala` por `numero`; `Matricula` por `numero`. Esto permite usarlos como claves de los índices de `CitaManager`.
- **Triple indexación:** `CitaManager` mantiene `citas_por_paciente`, `citas_por_medico` y `citas_por_sala` (dicts); el *lookup* es O(1) (la copia defensiva que devuelven los `get_citas_por_*` añade O(k)).
- **Abstracción real:** `Persona` no puede instanciarse directamente — su `__init__` lanza `TypeError` si `type(self) is Persona`; sólo se instancian `Medico` y `Paciente`.
- **`@classmethod`:** `Cita.from_csv_string(...)` y `HistoriaClinica.generar_numero_historia(...)` son métodos de clase (fábricas/utilidades).
- La descripción de cada clase y sus reglas está en [`REGLAS_NEGOCIO.md`](#parte-reglas) y [`HISTORIAS_USUARIO.md`](#parte-historias).



---

<a id="parte-estados"></a>

## 🔄 Diagramas de Estados (UML) — Sistema de Gestión Hospitalaria

**Versión**: 2.0 · **Fecha**: 2026

Máquinas de estado de los objetos del sistema que tienen un ciclo de vida. El único **estado almacenado** es el de la `Cita` (`EstadoCita`); los estados operativos de `Hospital` y `Departamento` son **derivados** (calculados por `esta_operativo()`), y se incluyen como complemento.

---

### 1. Ciclo de vida de la Cita (`EstadoCita`)

Una cita nace en `PROGRAMADA` y avanza por su ciclo de vida. Este diagrama muestra el **flujo recomendado por el negocio** (HU-12).

```mermaid
stateDiagram-v2
    direction LR

    [*] --> PROGRAMADA : programar_cita()

    PROGRAMADA --> EN_CURSO : llega el paciente
    PROGRAMADA --> CANCELADA : se cancela
    PROGRAMADA --> NO_ASISTIO : no se presenta
    EN_CURSO --> COMPLETADA : finaliza la consulta

    COMPLETADA --> [*]
    CANCELADA --> [*]
    NO_ASISTIO --> [*]

    note right of PROGRAMADA
        Estado inicial (RN-07.3 / RN-12.1).
        Se asigna automáticamente al crear la cita.
    end note
    note right of COMPLETADA
        Estados finales: COMPLETADA,
        CANCELADA y NO_ASISTIO.
    end note
```

| Estado | Descripción (`get_descripcion()`) | Tipo |
|--------|-----------------------------------|------|
| `PROGRAMADA` | Cita programada y confirmada | Inicial |
| `EN_CURSO` | Cita en curso | Intermedio |
| `COMPLETADA` | Cita completada exitosamente | Final |
| `CANCELADA` | Cita cancelada | Final |
| `NO_ASISTIO` | Paciente no asistió | Final |

> ⚠️ **Realidad de la implementación (RN-12.3):** `Cita.set_estado(estado)` **no impone restricciones de transición** — sólo valida que el valor sea un `EstadoCita`. Es decir, técnicamente *cualquier* estado puede pasar a *cualquier otro* (incluso "des-completar" una cita). El diagrama de arriba representa el ciclo **esperado/recomendado**, no un grafo de transiciones bloqueado por el código. Si en el futuro se quisiera forzar el flujo, habría que agregar la validación de la transición dentro de `set_estado`.

#### Variante: comportamiento real (transiciones no restringidas)

```mermaid
stateDiagram-v2
    [*] --> PROGRAMADA
    state "Cualquier EstadoCita" as Any
    PROGRAMADA --> Any
    Any --> Any : set_estado(otro)  (sin guardas, RN-12.3)
    Any --> [*]
    note right of Any
        EN_CURSO, COMPLETADA, CANCELADA, NO_ASISTIO.
        set_estado() acepta cualquiera, en cualquier momento.
    end note
```

---

### 2. Estado operativo del Departamento (derivado)

`Departamento.esta_operativo()` devuelve `True` cuando el departamento tiene al menos una sala (RN-02.3). No es un campo almacenado: se calcula al consultarlo.

```mermaid
stateDiagram-v2
    direction LR

    [*] --> NoOperativo : Departamento(nombre, especialidad)

    NoOperativo --> Operativo : crear_sala() / agregar_sala() (len(salas) ≥ 1)

    note right of NoOperativo
        esta_operativo() == False
        (departamento sin salas)
    end note
    note right of Operativo
        esta_operativo() == True.
        No existe método para quitar salas,
        por lo que no se regresa a NoOperativo.
    end note
```

---

### 3. Estado operativo del Hospital (derivado)

`Hospital.esta_operativo()` devuelve `True` cuando hay **al menos un departamento y TODOS están operativos** (RN-01.4). Como exige que *todos* tengan salas, el hospital **puede volver** a no-operativo si se agrega un departamento vacío.

```mermaid
stateDiagram-v2
    direction LR

    [*] --> NoOperativo : Hospital(nombre, direccion, telefono)

    NoOperativo --> Operativo : ≥1 depto y todos con ≥1 sala
    Operativo --> NoOperativo : se agrega un departamento sin salas

    note right of NoOperativo
        esta_operativo() == False:
        sin departamentos, o con algún
        departamento sin salas.
    end note
```

---

### Leyenda

| Notación | Significado |
|----------|-------------|
| `[*] -->` | Estado inicial (creación del objeto) |
| `--> [*]` | Estado final |
| `A --> B : etiqueta` | Transición y su disparador (método o condición) |
| `note ...` | Aclaración sobre el estado |

#### Notas de diseño
- **Único estado persistido:** `Cita.estado` (`EstadoCita`); se serializa por nombre en el CSV (CA-12.5 / HU-11).
- **Estados derivados:** los de `Hospital`/`Departamento` se calculan con `esta_operativo()` — no se guardan; reflejan el estado en el momento de la consulta.
- **Sin máquina de estados forzada:** el sistema es deliberadamente simple (RN-12.3). Las restricciones de transición de la `Cita` son una recomendación de negocio, no una regla impuesta por el código.

Detalle de las reglas en [`REGLAS_NEGOCIO.md`](#parte-reglas) (RN-12.x, RN-01.4, RN-02.3) y las historias en [`HISTORIAS_USUARIO.md`](#parte-historias) (HU-12).



---

<a id="parte-secuencia"></a>

## 🔀 Diagramas de Secuencia (UML) — Sistema de Gestión Hospitalaria

**Versión**: 2.0 · **Fecha**: 2026

Diagramas de secuencia de los flujos dinámicos del sistema: muestran **cómo colaboran los objetos en el tiempo** para cumplir cada operación. Complementan el [Diagrama de Clases](#parte-diagrama) (estructura estática) y los [Diagramas de Estados](#parte-estados) (ciclo de vida de la `Cita`).

Cada diagrama refleja el código real de `python_hospital/`. Los tags `[HU-XX]` (historia de usuario) y `RN-XX.X` (regla de negocio) trazan cada paso a su origen.

---

### 1. Programar una cita (camino feliz) — el corazón del sistema

`CitaManager.programar_cita()` es la operación central: valida bajo un `threading.Lock`, crea la `Cita`, la triple-indexa para consultas O(1) y actualiza las relaciones bidireccionales. Este es el flujo cuando **todas** las validaciones pasan.

```mermaid
sequenceDiagram
    autonumber
    actor Cliente as main / Cliente
    participant CM as CitaManager
    participant Lock as threading.Lock
    participant Med as Medico
    participant Sala as Sala
    participant Dep as Departamento
    participant Cita as Cita
    participant Pac as Paciente

    Cliente->>CM: programar_cita(paciente, medico, sala, fecha_hora, costo, observaciones)

    Note over CM: Pre-checks de nulidad (RN-07.5)
    CM->>CM: paciente / medico / sala no nulos?

    CM->>Lock: acquire()
    activate Lock

    Note over CM: RN-07.1 fecha futura · RN-07.2 costo > 0
    CM->>CM: _validar_cita(fecha_hora, costo)

    Note over CM: RN-08.1 médico libre (ventana 2 h)
    CM->>CM: _es_medico_disponible(medico, fecha_hora)
    CM->>CM: lee citas_por_medico[medico]

    Note over CM: RN-08.2 sala libre (ventana 2 h)
    CM->>CM: _es_sala_disponible(sala, fecha_hora)
    CM->>CM: lee citas_por_sala[sala]

    Note over CM: RN-09.1 especialidad compatible
    CM->>Med: especialidad
    CM->>Sala: get_departamento()
    Sala-->>CM: departamento
    CM->>Dep: especialidad
    Dep-->>CM: especialidad
    CM->>CM: medico.especialidad == depto.especialidad?

    CM->>Cita: new Cita(paciente, medico, sala, fecha_hora, costo, observaciones)
    Cita-->>CM: cita (estado = PROGRAMADA, RN-07.4)

    CM->>CM: citas.append(cita)
    CM->>CM: _actualizar_indice_paciente / _medico / _sala

    Note over CM: Relaciones bidireccionales (simetría)
    CM->>Pac: add_cita(cita)
    CM->>Med: add_cita(cita)
    CM->>Sala: add_cita(cita)

    CM->>Lock: release()
    deactivate Lock

    CM-->>Cliente: cita
```

| Paso | Método / Regla | Origen |
|------|----------------|--------|
| Pre-checks de nulidad | `raise ValueError` si `paciente`/`medico`/`sala` es `None` | RN-07.5 |
| Validar fecha y costo | `_validar_cita()` | RN-07.1, RN-07.2 |
| Disponibilidad médico | `_es_medico_disponible()` — `abs(Δ) < 2 h` | RN-08.1 |
| Disponibilidad sala | `_es_sala_disponible()` — `abs(Δ) < 2 h` | RN-08.2 |
| Especialidad compatible | `medico.especialidad == sala.get_departamento().especialidad` | RN-09.1 |
| Estado inicial | `EstadoCita.PROGRAMADA` por defecto | RN-07.4 |

---

### 2. Programar una cita (caminos de validación fallida)

Las cinco reglas se evalúan en orden. La **primera** que falla aborta la operación con una excepción y **no** se crea ninguna cita ni se toca ningún índice. Las violaciones de regla de negocio lanzan `CitaException`; los nulos lanzan `ValueError` **antes** de tomar el lock.

```mermaid
sequenceDiagram
    autonumber
    actor Cliente as main / Cliente
    participant CM as CitaManager

    Cliente->>CM: programar_cita(...)

    alt paciente/medico/sala == None
        CM-->>Cliente: ❌ raise ValueError (antes del lock)
    else parámetros no nulos
        Note over CM: --- dentro del threading.Lock ---
        alt fecha_hora en el pasado (RN-07.1)
            CM-->>Cliente: ❌ CitaException "cita en el pasado"
        else costo <= 0 (RN-07.2)
            CM-->>Cliente: ❌ CitaException "costo debe ser > 0"
        else médico ocupado < 2 h (RN-08.1)
            CM-->>Cliente: ❌ CitaException "médico no disponible"
        else sala ocupada < 2 h (RN-08.2)
            CM-->>Cliente: ❌ CitaException "sala no disponible"
        else especialidad incompatible (RN-09.1)
            CM-->>Cliente: ❌ CitaException "especialidad no coincide"
        else todas las validaciones OK
            CM->>CM: crear + indexar + vincular cita
            CM-->>Cliente: ✅ cita
        end
    end
```

> ⚠️ El orden importa: en `ejecutar_pruebas_validacion()` (main.py) las pruebas de costo y especialidad usan **fechas futuras** a propósito, para que falle la regla que se quiere probar y no la de fecha pasada, que se evalúa primero.

---

### 3. Armar la estructura del hospital (relaciones bidireccionales)

Antes de poder programar citas hay que construir el grafo de entidades. Cada `agregar_*` valida invariantes y **establece la relación en ambos sentidos**. La especialidad del médico debe coincidir con la del departamento **antes** de vincularlo.

```mermaid
sequenceDiagram
    autonumber
    actor Cliente as main / Cliente
    participant Hosp as Hospital
    participant Dep as Departamento
    participant Sala as Sala
    participant Med as Medico
    participant Pac as Paciente

    Note over Cliente,Pac: Crear hospital y departamentos
    Cliente->>Hosp: agregar_departamento(depto)
    Note over Hosp: RN-02.4 nombre único en el hospital
    Hosp->>Dep: set_hospital(self)
    Dep-->>Hosp: (depto.hospital ← hospital)

    Note over Cliente,Pac: Crear salas
    Cliente->>Dep: crear_sala("CARD-101", "Consultorio")
    Note over Dep: número único en el departamento
    Dep->>Sala: new Sala(numero, tipo)
    Dep->>Sala: set_departamento(self)
    Dep-->>Cliente: sala

    Note over Cliente,Pac: Asignar médico (especialidad debe coincidir)
    Cliente->>Dep: agregar_medico(medico)
    Note over Dep: RN-02.2 especialidad compatible<br/>RN-03.1 DNI único · RN-03.4 un solo depto
    Dep->>Med: especialidad
    Med-->>Dep: especialidad
    Dep->>Med: set_departamento(self)

    Note over Cliente,Pac: Registrar paciente (crea su HistoriaClinica)
    Cliente->>Hosp: agregar_paciente(paciente)
    Note over Hosp: RN-04.1 DNI único · RN-04.3 un solo hospital
    Hosp->>Pac: set_hospital(self)
```

| Operación | Invariantes que valida | Reglas |
|-----------|------------------------|--------|
| `agregar_departamento()` | nombre de departamento único | RN-02.4 |
| `crear_sala()` | número de sala único en el departamento | — |
| `agregar_medico()` | especialidad compatible · DNI único · un solo departamento | RN-02.2, RN-03.1, RN-03.4 |
| `agregar_paciente()` | DNI único · un solo hospital | RN-04.1, RN-04.3 |

---

### 4. Consultar citas (índice O(1))

Las consultas no recorren la lista completa: leen directamente del diccionario-índice correspondiente y devuelven una **copia defensiva** (mutar la lista devuelta no afecta el índice interno).

```mermaid
sequenceDiagram
    autonumber
    actor Cliente as main / Cliente
    participant CM as CitaManager

    Cliente->>CM: get_citas_por_paciente(paciente)
    CM->>CM: citas_por_paciente.get(paciente, [])
    CM->>CM: .copy()  (lista inmutable hacia afuera)
    CM-->>Cliente: List[Cita]  (O(1))

    Note over Cliente,CM: Análogo: get_citas_por_medico() y get_citas_por_sala().<br/>Para TODAS las citas: iterar el atributo público cita_manager.citas.
```

---

### 5. Cambiar el estado de una cita

Sólo `estado` y `observaciones` son mutables en una `Cita`; el núcleo (paciente, médico, sala, fecha, costo) es inmutable por convención. Como el modelo usa `validate_assignment=True`, la asignación directa dentro de `set_estado()` **revalida** el tipo en Pydantic.

```mermaid
sequenceDiagram
    autonumber
    actor Cliente as main / Cliente
    participant Cita as Cita
    participant V as Pydantic (validate_assignment)

    Cliente->>Cita: set_estado(EstadoCita.EN_CURSO)
    Cita->>Cita: isinstance(estado, EstadoCita)?
    alt no es EstadoCita
        Cita-->>Cliente: ❌ raise ValueError
    else válido
        Cita->>V: self.estado = estado
        V->>V: revalida tipo (validate_assignment)
        V-->>Cita: OK
        Cita-->>Cliente: (estado actualizado)
    end
```

> Ver los estados válidos y sus transiciones en [DIAGRAMA_ESTADOS.md](#parte-estados).

---

### 6. Persistencia — guardar citas en CSV

`guardar_citas()` serializa cada cita a una línea CSV (sin cabecera). Las comas en `observaciones` se escapan a `;` para no romper el formato.

```mermaid
sequenceDiagram
    autonumber
    actor Cliente as main / Cliente
    participant CM as CitaManager
    participant File as archivo.csv
    participant Cita as Cita

    Cliente->>CM: guardar_citas("citas_hospital.csv")
    CM->>File: open(filename, 'w', utf-8)
    loop por cada cita en self.citas
        CM->>Cita: to_csv_string()
        Note over Cita: DNI_Pac,DNI_Med,NumSala,FechaHora,Costo,Estado,Obs<br/>(comas en observaciones → ';')
        Cita-->>CM: línea CSV
        CM->>File: write(línea + '\n')
    end
    CM->>File: close()
    CM-->>Cliente: (archivo escrito)
```

---

### 7. Persistencia — cargar citas desde CSV

`cargar_citas()` **limpia primero** todo el estado, luego reconstruye cada cita resolviendo referencias contra tres mapas (`{dni: paciente}`, `{dni: medico}`, `{numero: sala}`). Cualquier fallo por línea se re-lanza como `CitaException`. Tras cargar, reconstruye índices **y** relaciones bidireccionales (simetría con `programar_cita`).

```mermaid
sequenceDiagram
    autonumber
    actor Cliente as main / Cliente
    participant CM as CitaManager
    participant Lock as threading.Lock
    participant File as archivo.csv
    participant Cita as Cita

    Cliente->>CM: cargar_citas(filename, pacientes, medicos, salas)
    CM->>Lock: acquire()
    activate Lock

    Note over CM: Limpia estado previo
    CM->>CM: citas.clear() + 3 índices.clear()

    CM->>File: open(filename, 'r', utf-8)
    loop por cada línea no vacía
        CM->>Cita: from_csv_string(linea, pacientes, medicos, salas)
        Note over Cita: split(',') == 7 campos?<br/>resuelve DNI/numero en los mapas
        alt referencia faltante o formato inválido
            Cita-->>CM: raise ValueError
            CM-->>Cliente: ❌ raise CitaException (aborta)
        else línea OK
            Cita-->>CM: cita
            CM->>CM: citas.append + reconstruye 3 índices
            CM->>Cita: paciente.add_cita / medico.add_cita / sala.add_cita
        end
    end
    CM->>Lock: release()
    deactivate Lock
    CM-->>Cliente: (estado reconstruido)
```

| Aspecto | Detalle |
|---------|---------|
| Mapas de resolución | `{dni: Paciente}`, `{dni: Medico}`, `{numero: Sala}` |
| Limpieza previa | `clear()` de la lista y los tres índices antes de cargar |
| Manejo de error | re-lanza cualquier `ValueError`/`CitaException` por línea como `CitaException` |
| Des-escape | `;` en observaciones vuelve a `,` |

---

### 8. Flujo macro del programa (`main.py`)

Vista de alto nivel de las 8 secciones que orquesta `main()`. Es el guion de la demostración end-to-end.

```mermaid
sequenceDiagram
    autonumber
    participant M as main()
    participant Hosp as Hospital
    participant CM as CitaManager

    M->>Hosp: 1. inicializar_hospital() — departamentos + salas
    M->>Hosp: 2. crear_medicos() — asigna a departamentos
    M->>Hosp: 3. registrar_pacientes() — + historias clínicas
    M->>CM: 4. programar_citas() — 3 citas (set_estado/set_observaciones)
    M->>CM: 5. mostrar_informacion_completa() — consultas O(1)
    M->>CM: 6. probar_persistencia() — guardar + cargar CSV (round-trip)
    M->>CM: 7. ejecutar_pruebas_validacion() — fuerza CitaException x3
    M->>Hosp: 8. mostrar_estadisticas_finales() — distribuciones
```

> Ejecutar con `python -m python_hospital.main` **desde la raíz del repo** (no `python main.py` dentro del paquete — los imports relativos fallan). Genera `citas_hospital.csv` en el directorio actual.
