# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A **hospital management system** in Python: hospital structure (departamentos, salas), staff (médicos), patients (pacientes) with auto-generated medical histories, and an appointment engine (citas) with business-rule validation and CSV persistence. It's a single demo program — there is no web server, CLI, or database. `main.py` wires everything together and runs an 8-section demonstration.

The code traces back to 12 user stories (`HISTORIAS_USUARIO.md`). Source comments carry `[HU-XX]` (user story) and `RN-XX.X` (business rule) tags — keep that traceability when adding logic.

## Running

```bash
# From the repo root (the directory that CONTAINS python_hospital/)
python -m python_hospital.main
```

This writes `citas_hospital.csv` to the current directory.

**Gotcha — run it as a module from the repo root, not `python main.py` inside the package.** The package uses relative imports (`from .entidades import ...`, `from ..entidades import ...`). So `cd python_hospital && python main.py` **fails** with `ImportError: attempted relative import with no known parent package`. Always run with `-m` from the parent of `python_hospital/`.

## Dependencies

- Python 3.8+ (verified working on 3.14)
- **Pydantic 2.x** — required, the entities are Pydantic models
- **pytest** — dev/test only

```bash
pip install -r python_hospital/requirements.txt   # runtime (pydantic)
pip install -e ".[dev]"                            # editable install + pytest (uses pyproject.toml)
```

## Architecture

Two layers, no framework:

- **`entidades/`** — domain model. All entities are **Pydantic `BaseModel`s** (NOT dataclasses). `Persona` is an abstract base (`BaseModel, ABC`) for `Medico` and `Paciente`. Three enums (`TipoSangre`, `EspecialidadMedica`, `EstadoCita`) carry behavior via `.get_descripcion()` (method) and `.codigo` (property).
- **`servicio/`** — `CitaService` is a `typing.Protocol` (the contract); `CitaManager` is the implementation. `CitaException` signals business-rule violations.

`main.py` is the runnable demo/entry point. Automated tests live in `tests/` (see Testing).

### CitaManager — the heart of the system

`programar_cita(paciente, medico, sala, fecha_hora, costo)` runs all validation under a `threading.Lock`, then triple-indexes the cita in three dicts (`citas_por_paciente`, `citas_por_medico`, `citas_por_sala`) for O(1) lookups, and updates both sides of the relationships (`paciente.add_cita`, `medico.add_cita`, `sala.add_cita`).

The five appointment rules enforced here:
1. `fecha_hora` must be in the future (`RN-07.1`)
2. `costo` must be `> 0` (`RN-07.2`)
3. Médico free — ≥2h gap from their other citas (`RN-08.1`)
4. Sala free — ≥2h gap (`RN-08.2`)
5. `medico.especialidad == sala.get_departamento().especialidad` (`RN-09.1`)

The 2-hour check is `abs((existente.fecha_hora - fecha_hora).total_seconds() / 3600) < 2`.

**Query method names** are `get_citas_por_paciente`, `get_citas_por_medico`, `get_citas_por_sala` — NOT `obtener_*` (a name from an earlier draft). There is no dedicated "all citas" method; iterate the public `cita_manager.citas` list.

### CSV persistence

Format (one cita per line, no header):
```
DNI_Paciente,DNI_Medico,Numero_Sala,FechaHora,Costo,Estado,Observaciones
```
- Save: `guardar_citas(filename)` → `Cita.to_csv_string()` per row.
- Load: `cargar_citas(filename, pacientes, medicos, salas)` — requires three resolution maps (`{dni: paciente}`, `{dni: medico}`, `{numero: sala}`) to rebind references via `Cita.from_csv_string`. It **clears existing state first**, and re-raises any per-line failure as `CitaException`.
- Commas in observaciones are escaped to `;`.

## Working with the entities (Pydantic specifics)

- **Keyword args only.** `Medico(nombre="...", dni="...", matricula=Matricula(numero="MP-12345"), ...)`. Positional args raise `TypeError`. Note `Matricula(numero="...")` — keyword even for the single field.
- **Hashability is custom and load-bearing.** Entities are dict keys in the triple index, so `Medico`/`Paciente`/`Sala`/`Matricula` implement `__hash__`/`__eq__` on their identity (`dni`, `numero`). Don't break these or the indexes silently misbehave.
- **Bidirectional relationships go through methods**, and the specialty must already match before linking:
  ```python
  hospital.agregar_departamento(depto)
  depto.crear_sala("CARD-101", "Consultorio")
  depto.agregar_medico(medico)   # requires medico.especialidad == depto.especialidad
  hospital.agregar_paciente(paciente)
  ```
- **Getters return defensive copies** (`get_departamentos()`, `get_salas()`, etc. do `.copy()`) — mutating the returned list does nothing to the model.
- Validation field constraints live on the model (`Field(pattern=r'^\d{7,8}$')` for DNI, `@field_validator` for matrícula `^MP-\d{4,6}$`). Config goes in `model_config = ConfigDict(...)` (Pydantic 2.x idiom — NOT the deprecated `class Config`). Immutable value objects (e.g. `Matricula`) use `ConfigDict(frozen=True)`.
- **Mutation validates.** Models set `validate_assignment=True`, so `cita.estado = ...` (and the `set_estado`/`set_observaciones`/`set_*` methods, which assign directly) re-run validation. Do NOT reach for `object.__setattr__` — that bypasses validation.
- `HistoriaClinica` is auto-created with a `Paciente`, numbered `HC-{DNI}-{AÑO}`.
- **Identity fields are immutable**, even though the model is mutable elsewhere: `dni`, `Sala.numero`, `Departamento.especialidad`, `HistoriaClinica.numero` and `Matricula` cannot be reassigned (reassigning raises). Non-identity fields stay mutable.
- **Uniqueness + exclusive relationships are enforced on link.** A hospital rejects a second paciente/médico with a duplicate `dni` and a duplicate department name; re-adding the same paciente is idempotent. A paciente belongs to exactly one hospital and a médico to exactly one departamento — these invariants live in the `agregar_*` methods, not just the demo. `Departamento`/`Hospital` "operativo" checks require at least one sala (and a departamento-with-sala), respectively.

## Testing

```bash
python -m pytest                                          # whole suite, from repo root
python -m pytest tests/test_cita_manager.py              # one file
python -m pytest tests/test_cita_manager.py::test_rechaza_fecha_pasada   # one test
python -m pytest -k "especialidad"                       # by name substring
```

Config lives in `pyproject.toml` (`[tool.pytest.ini_options]`); `pythonpath = ["."]` lets tests `import python_hospital.*` without installing. Four test files: `test_entidades.py` (entity validation), `test_cita_manager.py` (the five CitaManager business rules), `test_persistencia.py` (CSV round-trip), and `test_invariantes.py` (identity-field immutability, DNI/name uniqueness, exclusive relationships, `programar_cita` None-checks, "operativo" preconditions). Shared fixtures (`hospital`, `cardiologo`, `paciente`, `sala_cardio`, `sala_pediatria`, `manager`, `fecha_futura`) are in `tests/conftest.py`.

Use relative dates (`datetime.now() ± timedelta`) in tests — never hardcode dates, or future-date validations silently rot (the original `main.py` had exactly this bug: hardcoded dates that drifted into the past, making the cost/specialty checks pass for the wrong reason).

## Project docs

Spanish docs at the repo root: `VISION_Y_ALCANCE.md` (mission/scope), `HISTORIAS_USUARIO.md` (user stories), `CASOS_DE_USO.md` (use cases), `REGLAS_NEGOCIO.md` (business rules), `DIAGRAMA_CLASES.md` (UML class diagram), `DIAGRAMA_ESTADOS.md` (UML state diagrams). **`proyecto.md` is GENERATED** — it concatenates those six (in `PARTS` order) via `python build_proyecto.py`. Never hand-edit `proyecto.md`; edit the source docs and regenerate. Diagrams use Mermaid; `build_proyecto.py` preserves fenced code blocks when demoting headings.
