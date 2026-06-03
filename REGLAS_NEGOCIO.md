# 📐 Reglas de Negocio — Sistema de Gestión Hospitalaria

**Proyecto**: Sistema de Gestión Hospitalaria
**Versión**: 2.0 · **Fecha**: 2026
**Alcance**: Este documento consolida TODAS las reglas de negocio (`RN-XX.X`) del sistema y, para cada una, indica **dónde y cómo se aplica en el código** y **qué excepción lanza**. Es la fuente de verdad operativa: refleja lo que el código realmente hace, no intenciones.

> Las historias de usuario completas (con criterios de aceptación y ejemplos) están en [`HISTORIAS_USUARIO.md`](HISTORIAS_USUARIO.md). Acá están sólo las reglas, en seco.

---

## Cómo se aplican las reglas (3 capas)

El sistema valida en tres niveles distintos, cada uno con su tipo de error:

| Capa | Dónde | Mecanismo | Excepción |
|------|-------|-----------|-----------|
| **Modelo** | Entidades Pydantic (`entidades/`) | `Field(...)`, `@field_validator`, `@model_validator`, `Field(frozen=True)` | `pydantic.ValidationError` |
| **Entidad** | Métodos de las entidades (`agregar_medico`, `crear_sala`, `agregar_paciente`, …) | Chequeos explícitos en el método | `ValueError` |
| **Servicio** | `CitaManager` (lógica de negocio de citas) | Validaciones en `programar_cita` / `cargar_citas` | `CitaException` |

### Estado de cada regla

- 🟢 **Automática** — el código la impone; violarla lanza una excepción.
- 🔵 **Consultable** — invariante expuesto vía método (p. ej. `esta_operativo()`); no bloquea la construcción incremental, pero permite verificar el estado.
- ⚪ **Por convención** — no hay un setter/método que la viole (no se expone forma de romperla), pero no hay un chequeo activo que la imponga.

---

## Validaciones de datos (transversales)

Aplican a toda entidad que tenga estos campos. Se validan **en el modelo** (al instanciar) → `ValidationError`.

| Campo | Regla | Patrón / Condición | Inmutable |
|-------|-------|--------------------|-----------|
| `dni` | 7-8 dígitos numéricos | `^\d{7,8}$` | 🟢 Sí (`Field(frozen=True)`) |
| `matricula.numero` | Formato matrícula profesional | `^MP-\d{4,6}$` | 🟢 Sí (modelo `frozen`) |
| `costo` | Mayor que cero | `> 0` (`Field(gt=0)`) | — |
| Strings obligatorios | No nulos ni vacíos tras `strip()` | `len(v.strip()) > 0` | — |

---

## Épica 1 — Estructura Organizativa

### HU-01 · Hospital

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-01.1** | El nombre del hospital es obligatorio y no vacío | `@field_validator` en `Hospital` → `ValidationError` | 🟢 |
| **RN-01.2** | La dirección es obligatoria y no vacía | `@field_validator` en `Hospital` → `ValidationError` | 🟢 |
| **RN-01.3** | El teléfono es obligatorio y no vacío | `@field_validator` en `Hospital` → `ValidationError` | 🟢 |
| **RN-01.4** | El hospital necesita ≥1 departamento operativo para operar | `Hospital.esta_operativo()` (requiere ≥1 depto con ≥1 sala) | 🔵 |
| **RN-01.5** | Las relaciones hospital↔departamento y hospital↔paciente son bidireccionales | `agregar_departamento()` / `agregar_paciente()` setean la referencia inversa | 🟢 |

### HU-02 · Departamento

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-02.1** | La especialidad del departamento es inmutable | `especialidad = Field(..., frozen=True)` → `ValidationError` al reasignar | 🟢 |
| **RN-02.2** | Sólo se asignan médicos con especialidad compatible | `Departamento.agregar_medico()` → `ValueError` si `medico.especialidad != self.especialidad` | 🟢 |
| **RN-02.3** | Un departamento necesita ≥1 sala para funcionar | `Departamento.esta_operativo()` (`len(salas) > 0`) | 🔵 |
| **RN-02.4** | El nombre del departamento es único dentro del hospital | `Hospital.agregar_departamento()` → `ValueError: "Ya existe un departamento con el nombre '…'"` | 🟢 |
| **RN-02.5** | Relaciones departamento↔médico y departamento↔sala bidireccionales | `agregar_medico()` / `agregar_sala()` setean la referencia inversa | 🟢 |

### HU-06 · Sala

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-06.1** | La sala pertenece exclusivamente a un departamento | `Sala.set_departamento()` (asignada al crearse vía `crear_sala`) | ⚪ |
| **RN-06.2** | El número de sala es inmutable | `numero = Field(..., frozen=True)` → `ValidationError` | 🟢 |
| **RN-06.3** | El tipo de sala es descriptivo (no afecta funcionalidad) | Campo libre `tipo` (mutable) | — |
| **RN-06.4** | Una sala puede tener múltiples citas (en horarios distintos) | `Sala.add_cita()` acumula | — |
| **RN-06.5** | Dos salas pueden compartir tipo pero no número (único en el depto) | `Departamento.crear_sala()` → `ValueError: "Ya existe una sala con el número '…'"` | 🟢 |

---

## Épica 2 — Personal y Pacientes

### HU-03 · Médico

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-03.1** | El DNI del médico es único en el sistema | `Departamento.agregar_medico()` → `ValueError: "Ya existe un médico registrado con DNI '…'"` (alcance hospital si el depto ya tiene hospital; si no, el depto) | 🟢 |
| **RN-03.2** | La matrícula sigue el formato `MP-\d{4,6}` | `@field_validator` en `Matricula` → `ValidationError` | 🟢 |
| **RN-03.3** | La especialidad del médico coincide con la del departamento | `agregar_medico()` (`ValueError`) y `programar_cita()` (`CitaException`, ver RN-09.1) | 🟢 |
| **RN-03.4** | Un médico pertenece a un solo departamento a la vez | `agregar_medico()` → `ValueError: "El médico ya pertenece a otro departamento"` | 🟢 |
| **RN-03.5** | La matrícula profesional es inmutable | `Matricula` es modelo `frozen` → `ValidationError` | 🟢 |
| **RN-03.6** | El médico hereda las validaciones de `Persona` | Herencia de `Persona(BaseModel, ABC)` (DNI, nombre, etc.) | 🟢 |

### HU-04 · Paciente

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-04.1** | El DNI del paciente es único en el sistema | `Hospital.agregar_paciente()` → `ValueError: "Ya existe un paciente registrado con DNI '…'"` | 🟢 |
| **RN-04.2** | Teléfono y dirección son **obligatorios** y no vacíos | `Field(..., min_length=1)` + `@field_validator` → `ValidationError` | 🟢 |
| **RN-04.3** | Un paciente está registrado en un solo hospital a la vez | `agregar_paciente()` → `ValueError: "El paciente ya está registrado en otro hospital"` | 🟢 |
| **RN-04.4** | La historia clínica se auto-genera con formato `HC-{DNI}-{AÑO}` | `@model_validator(mode='after')` en `Paciente` | 🟢 |
| **RN-04.5** | El paciente hereda las validaciones de `Persona` | Herencia de `Persona` | 🟢 |

### HU-05 · Historia Clínica

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-05.1** | El número sigue el formato `HC-{DNI}-{AÑO}` | Generado por `HistoriaClinica.generar_numero_historia()`; el validador exige prefijo `HC-` → `ValueError` | 🟢 (parcial: valida prefijo) |
| **RN-05.2** | El número de historia es inmutable | `numero_historia = Field(..., frozen=True)` → `ValidationError` | 🟢 |
| **RN-05.3** | Una historia pertenece exclusivamente a un paciente | Asignada en la auto-creación (`paciente=self`) | ⚪ |
| **RN-05.4** | Sólo se agregan registros (no se eliminan); cada registro no vacío | `agregar_diagnostico/tratamiento/alergia()` → `ValueError` si vacío. No existen métodos de borrado | 🟢 (alta) / ⚪ (no-borrado) |
| **RN-05.5** | La fecha de creación se registra automáticamente | `fecha_creacion = Field(default_factory=datetime.now)` | 🟢 |

---

## Épica 3 — Sistema de Citas

### HU-07 · Programación de Citas

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-07.1** | La fecha/hora debe ser estrictamente futura | `CitaManager._validar_cita()` → `CitaException: "No se puede programar una cita en el pasado."` | 🟢 |
| **RN-07.2** | El costo debe ser > 0 (tipo `Decimal`) | `_validar_cita()` → `CitaException: "El costo debe ser mayor que cero."` + `Cita.costo = Field(gt=0)` (`ValidationError`) | 🟢 |
| **RN-07.3** | El estado inicial de toda cita es `PROGRAMADA` | `Cita.estado = EstadoCita.PROGRAMADA` (default) | 🟢 |
| **RN-07.4** | Las observaciones son opcionales | `Cita.observaciones = ""` (default); parámetro opcional en `programar_cita(...)` | — |
| **RN-07.5** | Una cita vincula exactamente un paciente, un médico y una sala (no nulos) | `programar_cita()` → `ValueError` si `paciente`/`medico`/`sala` es `None` | 🟢 |

### HU-08 · Validación de Disponibilidad

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-08.1** | ≥2 horas entre citas del mismo médico | `_es_medico_disponible()` → `programar_cita()` lanza `CitaException: "El médico no está disponible…"` | 🟢 |
| **RN-08.2** | ≥2 horas entre citas en la misma sala | `_es_sala_disponible()` → `programar_cita()` lanza `CitaException: "La sala no está disponible…"` | 🟢 |
| **RN-08.3** | La validación usa el valor absoluto de la diferencia | `abs((existente.fecha_hora - fecha_hora).total_seconds())` | 🟢 |
| **RN-08.4** | La diferencia se calcula en segundos y se convierte a horas | `… / 3600`, se compara `< 2` | 🟢 |
| **RN-08.5** | Si hay conflicto, la cita no se programa y se lanza excepción | `programar_cita()` aborta antes de crear la `Cita` | 🟢 |

### HU-09 · Validación de Especialidades

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-09.1** | La especialidad del médico debe igualar la del departamento de la sala | `programar_cita()` → `CitaException: "La especialidad del médico (…) no coincide con el departamento de la sala (…)"` | 🟢 |
| **RN-09.2/.3/.4** | Casos particulares (cardiólogo→cardiología, etc.) — son instancias de RN-09.1 | Cubiertos por la comparación de enums `EspecialidadMedica` | 🟢 |

### HU-12 · Estados de Cita

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-12.1** | Toda cita nueva tiene estado `PROGRAMADA` por defecto | Default del campo `estado` (= RN-07.3) | 🟢 |
| **RN-12.2** | Estados posibles: `PROGRAMADA`, `EN_CURSO`, `COMPLETADA`, `CANCELADA`, `NO_ASISTIO` | Enum `EstadoCita` (5 miembros); `set_estado()` valida el tipo → `ValueError` si no es `EstadoCita` | 🟢 |
| **RN-12.3** | No hay restricciones de transición entre estados (sistema simple) | `set_estado()` acepta cualquier `EstadoCita` | ⚪ (intencional) |

---

## Épica 4 — Consultas y Persistencia

### HU-10 · Consulta de Citas

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-10.1** | Las consultas usan índices hash (lookup O(1); la copia defensiva devuelta es O(k)) | 3 `dict` en `CitaManager` | 🟢 |
| **RN-10.2** | Se mantienen 3 índices: por paciente, por médico, por sala | `citas_por_paciente`, `citas_por_medico`, `citas_por_sala` | 🟢 |
| **RN-10.3** | Las listas retornadas son copias defensivas | `get_citas_por_*()` retornan `.copy()` | 🟢 |
| **RN-10.4** | Si no hay citas para una entidad, se retorna lista vacía | `.get(entidad, []).copy()` | 🟢 |
| **RN-10.5** | Los índices se actualizan automáticamente al programar | `programar_cita()` actualiza los 3 índices | 🟢 |

> Para todas las citas del sistema se usa el atributo público `cita_manager.citas` (no hay método dedicado).

### HU-11 · Persistencia CSV

| Regla | Enunciado | Aplicación | Estado |
|-------|-----------|------------|--------|
| **RN-11.1** | Formato: `DNI_Paciente,DNI_Medico,Numero_Sala,FechaHora,Costo,Estado,Observaciones` | `Cita.to_csv_string()` / `from_csv_string()` | 🟢 |
| **RN-11.2** | Codificación UTF-8 | `open(..., encoding='utf-8')` | 🟢 |
| **RN-11.3** | Las comas en observaciones se reemplazan por `;` | `observaciones.replace(',', ';')` al guardar; inverso al cargar | 🟢 |
| **RN-11.4** | Fechas en ISO 8601 | `fecha_hora.isoformat()` / `datetime.fromisoformat()` | 🟢 |
| **RN-11.5** | Al cargar se requieren mapas de resolución (paciente/médico/sala por DNI/número) | Parámetros de `cargar_citas(filename, pacientes, medicos, salas)` | 🟢 |
| **RN-11.6** | Si una entidad referenciada no existe, **se aborta la carga** lanzando `CitaException` | `cargar_citas()` imprime la línea y relanza `CitaException` (no continúa) | 🟢 |

---

## Inmutabilidad — resumen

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

## Tipos de excepción

| Excepción | Origen | Se usa para |
|-----------|--------|-------------|
| `pydantic.ValidationError` | Capa de modelo | Formato/tipo de datos inválido, campo obligatorio vacío, reasignar un campo inmutable |
| `ValueError` | Capa de entidad | Argumentos nulos, duplicados (DNI, nombre de depto, número de sala), relaciones exclusivas violadas, registros de historia vacíos |
| `CitaException` | Capa de servicio (`servicio/cita_exception.py`) | Reglas de negocio de citas: fecha pasada, costo ≤ 0, disponibilidad, especialidad incompatible, error al cargar CSV |

---

*Reglas verificadas contra el código y cubiertas por la suite `tests/` (52 tests). Para el detalle de implementación, ver el código en `python_hospital/` y la guía técnica en [`CLAUDE.md`](CLAUDE.md).*
