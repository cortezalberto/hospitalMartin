# 🔀 Diagramas de Secuencia (UML) — Sistema de Gestión Hospitalaria

**Versión**: 2.0 · **Fecha**: 2026

Diagramas de secuencia de los flujos dinámicos del sistema: muestran **cómo colaboran los objetos en el tiempo** para cumplir cada operación. Complementan el [Diagrama de Clases](DIAGRAMA_CLASES.md) (estructura estática) y los [Diagramas de Estados](DIAGRAMA_ESTADOS.md) (ciclo de vida de la `Cita`).

Cada diagrama refleja el código real de `python_hospital/`. Los tags `[HU-XX]` (historia de usuario) y `RN-XX.X` (regla de negocio) trazan cada paso a su origen.

---

## 1. Programar una cita (camino feliz) — el corazón del sistema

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

## 2. Programar una cita (caminos de validación fallida)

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

## 3. Armar la estructura del hospital (relaciones bidireccionales)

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

## 4. Consultar citas (índice O(1))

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

## 5. Cambiar el estado de una cita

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

> Ver los estados válidos y sus transiciones en [DIAGRAMA_ESTADOS.md](DIAGRAMA_ESTADOS.md).

---

## 6. Persistencia — guardar citas en CSV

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

## 7. Persistencia — cargar citas desde CSV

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

## 8. Flujo macro del programa (`main.py`)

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
