# 🔄 Diagramas de Estados (UML) — Sistema de Gestión Hospitalaria

**Versión**: 2.0 · **Fecha**: 2026

Máquinas de estado de los objetos del sistema que tienen un ciclo de vida. El único **estado almacenado** es el de la `Cita` (`EstadoCita`); los estados operativos de `Hospital` y `Departamento` son **derivados** (calculados por `esta_operativo()`), y se incluyen como complemento.

---

## 1. Ciclo de vida de la Cita (`EstadoCita`)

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

### Variante: comportamiento real (transiciones no restringidas)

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

## 2. Estado operativo del Departamento (derivado)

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

## 3. Estado operativo del Hospital (derivado)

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

## Leyenda

| Notación | Significado |
|----------|-------------|
| `[*] -->` | Estado inicial (creación del objeto) |
| `--> [*]` | Estado final |
| `A --> B : etiqueta` | Transición y su disparador (método o condición) |
| `note ...` | Aclaración sobre el estado |

### Notas de diseño
- **Único estado persistido:** `Cita.estado` (`EstadoCita`); se serializa por nombre en el CSV (CA-12.5 / HU-11).
- **Estados derivados:** los de `Hospital`/`Departamento` se calculan con `esta_operativo()` — no se guardan; reflejan el estado en el momento de la consulta.
- **Sin máquina de estados forzada:** el sistema es deliberadamente simple (RN-12.3). Las restricciones de transición de la `Cita` son una recomendación de negocio, no una regla impuesta por el código.

Detalle de las reglas en [`REGLAS_NEGOCIO.md`](REGLAS_NEGOCIO.md) (RN-12.x, RN-01.4, RN-02.3) y las historias en [`HISTORIAS_USUARIO.md`](HISTORIAS_USUARIO.md) (HU-12).
