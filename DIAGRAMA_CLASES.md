# 🧩 Diagrama de Clases (UML) — Sistema de Gestión Hospitalaria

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

## Leyenda

### Estereotipos
- `<<abstract>>` — `Persona` es clase base abstracta (`BaseModel, ABC`); no se instancia directamente.
- `<<enumeration>>` — enums con comportamiento (`codigo`, `get_descripcion()`).
- `<<interface>>` — `CitaService` es un `typing.Protocol` (contrato); `CitaManager` lo realiza.
- `<<frozen>>` / `🔒` — modelo o campo inmutable vía Pydantic.

### Campos inmutables (🔒)
| Clase | Campo | Mecanismo |
|-------|-------|-----------|
| `Persona` (Médico/Paciente) | `dni` | `Field(frozen=True)` |
| `Departamento` | `especialidad` | `Field(frozen=True)` |
| `Sala` | `numero` | `Field(frozen=True)` |
| `HistoriaClinica` | `numero_historia` | `Field(frozen=True)` |
| `Matricula` | `numero` | modelo completo `ConfigDict(frozen=True)` |

### Tipos de relación
| Notación | Significado | Ejemplo en el sistema |
|----------|-------------|------------------------|
| `<\|--` | Herencia | `Persona` → `Medico`, `Paciente` |
| `<\|..` | Realización de interfaz | `CitaService` ← `CitaManager` |
| `*--` | Composición (el todo posee a la parte) | `Paciente` ◆ `HistoriaClinica`; `Medico` ◆ `Matricula` |
| `o--` | Agregación (referencia, ciclo de vida independiente) | `Hospital` ◇ `Departamento`/`Paciente`; `Departamento` ◇ `Sala`/`Medico` |
| `-->` | Asociación dirigida | `Cita` → `Paciente`/`Medico`/`Sala` |
| `..>` | Dependencia / uso | `CitaManager` ⇢ `Cita`, `CitaException`; entidades ⇢ enums |

### Notas de diseño
- **Bidireccionalidad:** `Cita` referencia a paciente/médico/sala **y** cada uno mantiene su lista `citas`. La consistencia la garantizan los métodos `agregar_*` / `add_cita`.
- **Identidad y hashing:** `Medico` y `Paciente` definen `__hash__`/`__eq__` por `dni`; `Sala` por `numero`; `Matricula` por `numero`. Esto permite usarlos como claves de los índices de `CitaManager`.
- **Triple indexación:** `CitaManager` mantiene `citas_por_paciente`, `citas_por_medico` y `citas_por_sala` (dicts); el *lookup* es O(1) (la copia defensiva que devuelven los `get_citas_por_*` añade O(k)).
- **Abstracción real:** `Persona` no puede instanciarse directamente — su `__init__` lanza `TypeError` si `type(self) is Persona`; sólo se instancian `Medico` y `Paciente`.
- **`@classmethod`:** `Cita.from_csv_string(...)` y `HistoriaClinica.generar_numero_historia(...)` son métodos de clase (fábricas/utilidades).
- La descripción de cada clase y sus reglas está en [`REGLAS_NEGOCIO.md`](REGLAS_NEGOCIO.md) y [`HISTORIAS_USUARIO.md`](HISTORIAS_USUARIO.md).
