#!/usr/bin/env python3
"""
Genera `proyecto.md` integrando los cuatro documentos del proyecto en uno solo.

`proyecto.md` es una VISTA COMPILADA: no se edita a mano. Para actualizarlo,
editá los archivos fuente y volvé a ejecutar:

    python build_proyecto.py

Qué hace:
- Baja un nivel los encabezados de cada doc (#→##) para dejar un único H1 maestro,
  sin tocar los `#` dentro de bloques de código (comentarios Python).
- Reescribe los enlaces cruzados entre los 4 docs a anclas internas de proyecto.md.
"""

import re
import pathlib

# (archivo fuente, ancla interna, título de la parte)
PARTS = [
    ("VISION_Y_ALCANCE.md",  "parte-vision",    "Parte 1 — Misión, Visión y Alcance"),
    ("HISTORIAS_USUARIO.md", "parte-historias", "Parte 2 — Historias de Usuario"),
    ("CASOS_DE_USO.md",      "parte-casos",     "Parte 3 — Casos de Uso"),
    ("REGLAS_NEGOCIO.md",    "parte-reglas",    "Parte 4 — Reglas de Negocio"),
    ("DIAGRAMA_CLASES.md",   "parte-diagrama",  "Parte 5 — Diagrama de Clases (UML)"),
    ("DIAGRAMA_ESTADOS.md",  "parte-estados",   "Parte 6 — Diagramas de Estados (UML)"),
    ("DIAGRAMA_SECUENCIA.md","parte-secuencia", "Parte 7 — Diagramas de Secuencia (UML)"),
]
LINK_MAP = {fn: f"#{anchor}" for fn, anchor, _ in PARTS}

HEADER = """# 📚 Proyecto — Sistema de Gestión Hospitalaria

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
"""


def transform(text: str) -> str:
    """Baja un nivel los encabezados (fuera de code fences) y reescribe enlaces."""
    out, in_fence = [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            out.append(line)
            continue
        if not in_fence and re.match(r'^#{1,5} ', line):
            line = "#" + line  # demote one level (un solo H1 maestro)
        out.append(line)
    text = "\n".join(out)
    for fn, anchor in LINK_MAP.items():
        text = text.replace(f"]({fn})", f"]({anchor})")
    return text


def main() -> None:
    root = pathlib.Path(__file__).parent
    chunks = [HEADER]
    for fn, anchor, _ in PARTS:
        content = transform((root / fn).read_text(encoding="utf-8"))
        chunks.append(f'\n\n---\n\n<a id="{anchor}"></a>\n\n{content}')
    (root / "proyecto.md").write_text("\n".join(chunks), encoding="utf-8")
    print(f"proyecto.md generado a partir de {len(PARTS)} documentos fuente.")


if __name__ == "__main__":
    main()
