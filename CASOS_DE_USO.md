# 🎬 Casos de Uso — Sistema de Gestión Hospitalaria

**Proyecto**: Sistema de Gestión Hospitalaria
**Versión**: 2.0 · **Fecha**: 2026

Este documento describe los **casos de uso (CU)** del sistema: quién hace qué, el flujo paso a paso, y qué ocurre cuando algo sale mal (flujos alternativos). Cada caso está mapeado a las historias de usuario ([`HISTORIAS_USUARIO.md`](HISTORIAS_USUARIO.md)) y a las reglas de negocio ([`REGLAS_NEGOCIO.md`](REGLAS_NEGOCIO.md)).

> **Nota importante:** el sistema **no tiene interfaz gráfica ni CLI**. Los actores interactúan a través de la **API de las clases** (entidades + `CitaManager`), tal como lo demuestra `python_hospital/main.py`. Por eso los flujos se describen como secuencias de operaciones/llamadas a métodos, no como pantallas.

---

## 👥 Actores

| Actor | Rol | Casos de uso |
|-------|-----|--------------|
| **Administrador del sistema** | Configura la estructura del hospital (hospital, departamentos, salas) | CU-01 |
| **Administrador de personal** | Registra y asigna médicos | CU-02 |
| **Recepcionista** | Registra pacientes y programa/consulta citas | CU-03, CU-05, CU-07 |
| **Personal médico (Médico)** | Mantiene historias clínicas y actualiza el estado de las citas | CU-04, CU-06 |
| **Operador de datos** | Persiste y recupera la información (CSV) | CU-08, CU-09 |
| **Sistema** *(actor de apoyo)* | Auto-genera historias clínicas, valida reglas, mantiene índices | — |

---

## 🗺️ Diagrama de casos de uso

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

## 📋 Resumen de casos de uso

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

## CU-01 · Configurar el hospital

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

## CU-02 · Registrar médico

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

## CU-03 · Registrar paciente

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

## CU-04 · Gestionar historia clínica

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

## CU-05 · Programar cita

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

## CU-06 · Cambiar estado de una cita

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

## CU-07 · Consultar citas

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

## CU-08 · Guardar citas en CSV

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

## CU-09 · Cargar citas desde CSV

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

## Trazabilidad CU → HU → RN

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
