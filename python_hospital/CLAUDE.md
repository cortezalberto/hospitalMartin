# CLAUDE.md — notas Python (`python_hospital/`)

> La guía canónica del proyecto está en el **`CLAUDE.md` de la raíz**. Este archivo
> sólo agrega contexto específico de Python/Pydantic. Si algo se contradice, manda
> el de la raíz.

Este paquete es una **refactorización del sistema Java original a Python**, pasando
de la idea inicial de dataclasses a **modelos Pydantic 2.x** para validación
declarativa. Las entidades NO son dataclasses ni usan `__post_init__`.

## Ejecución

```bash
# Desde la raíz del repo (la carpeta que contiene a python_hospital/)
python -m python_hospital.main
```

El paquete usa imports relativos (`from .entidades import ...`,
`from ..entidades import ...`), así que se ejecuta como módulo. `cd python_hospital
&& python main.py` falla con `ImportError: attempted relative import...`. Ver la raíz.

## Tests

```bash
python -m pytest   # desde la raíz; config en pyproject.toml
```

## Dependencias

- Python 3.8+
- **Pydantic 2.x** (`pip install -r requirements.txt`)

## Patrón de validación con Pydantic (NO dataclasses)

```python
import re
from pydantic import BaseModel, ConfigDict, Field, field_validator

class Matricula(BaseModel):
    model_config = ConfigDict(frozen=True)   # inmutable (equivalente a final/value object)

    numero: str = Field(..., min_length=1)

    @field_validator('numero')
    @classmethod
    def validar_formato(cls, v: str) -> str:
        if not re.match(r'^MP-\d{4,6}$', v):
            raise ValueError("Formato inválido")
        return v
```

> Pydantic 2.x: la config va en `model_config = ConfigDict(...)`. El `class Config`
> anidado está **deprecado** — no lo uses.

Puntos clave para no romper nada:

- **Instanciación con keyword args**: `Matricula(numero="MP-12345")`. Posicional
  lanza `TypeError`.
- **`__hash__`/`__eq__` propios**: `Medico`, `Paciente`, `Sala` y `Matricula` son
  claves de los índices de `CitaManager`, así que su hash/igualdad va por identidad
  (`dni`, `numero`). Si los rompés, los índices fallan en silencio.
- **Getters defensivos**: `get_departamentos()`, `get_salas()`, `get_medicos()`,
  `get_citas()`, etc. devuelven `.copy()`. Mutar la lista devuelta no afecta al
  modelo. Se conservan estos (encapsulan una copia); los getters bobos de paso
  (`get_nombre`, `get_costo`, …) se eliminaron a favor del acceso directo
  (`hospital.nombre`, `cita.costo`).
- **Sin `object.__setattr__`**: con `validate_assignment=True`, los setters
  (`set_estado`, `set_departamento`, …) asignan directo (`self.x = v`) y eso
  revalida. No usar `object.__setattr__` (saltea la validación).
- **`Persona`** es `BaseModel, ABC` (abstracta). `Config.arbitrary_types_allowed`
  y `validate_assignment` están activos donde hace falta.

## Equivalencias Java → Python (versión Pydantic)

| Concepto Java | Equivalente Python |
|---------------|--------------------|
| `final` (campos) | `model_config = ConfigDict(frozen=True)` |
| `Objects.requireNonNull()` | `Field(...)` + `@field_validator` |
| `Collections.unmodifiableList()` | `.copy()` en getters |
| `ConcurrentHashMap` | `dict` + `threading.Lock` |
| `BigDecimal` | `decimal.Decimal` |
| `LocalDateTime` / `LocalDate` | `datetime.datetime` / `datetime.date` |
| Lombok `@Data` | Pydantic `BaseModel` |
| Interface | `typing.Protocol` (`CitaService`) |
| `abstract class` | `ABC` (combinado con `BaseModel`) |
| `enum` | `enum.Enum` con `get_descripcion()` |

## API real de consulta

Los métodos de consulta de `CitaManager` son `get_citas_por_paciente`,
`get_citas_por_medico`, `get_citas_por_sala` (NO `obtener_*`). Para todas las citas
del sistema, usar el atributo `cita_manager.citas` (no hay método dedicado).
