# 🎯 Misión, Visión, Objetivos y Alcance — Sistema de Gestión Hospitalaria

**Proyecto**: Sistema de Gestión Hospitalaria
**Versión**: 2.0 · **Fecha**: 2026
**Naturaleza**: Proyecto académico (modelo de dominio en Python + Pydantic 2.x)

Este documento define el **marco estratégico** del sistema: su razón de ser, hacia dónde apunta, qué se propone lograr y, sobre todo, **dónde están sus límites**. Las funcionalidades concretas se detallan en [`HISTORIAS_USUARIO.md`](HISTORIAS_USUARIO.md), [`CASOS_DE_USO.md`](CASOS_DE_USO.md) y [`REGLAS_NEGOCIO.md`](REGLAS_NEGOCIO.md).

---

## 🧭 Misión

Proveer un **modelo de dominio robusto y rigurosamente validado** para la gestión de la estructura organizativa de un hospital —departamentos, salas, personal médico y pacientes— y para la **programación de citas médicas** con reglas de negocio explícitas y verificables.

De forma deliberada, el sistema cumple además una **misión educativa**: servir como referencia clara y honesta de arquitectura limpia, separación de capas, patrones de diseño y validación declarativa con Pydantic, donde *cada requisito es trazable hasta el código y cada regla está respaldada por pruebas*.

## 🔭 Visión

Evolucionar desde un **núcleo de dominio en memoria** hacia una **plataforma de gestión hospitalaria completa** —con persistencia en base de datos, API de servicios y control de acceso— **sin sacrificar nunca** los principios que le dan valor: integridad de datos garantizada por el modelo, reglas de negocio explícitas y la trazabilidad requisito → regla → código → prueba.

Que el proyecto sea, para quien lo lea, un ejemplo de cómo se construye software mantenible: el código dice la verdad, la documentación no miente, y las pruebas lo demuestran.

---

## 🎯 Objetivos del sistema (generales)

1. **Modelar fielmente** el dominio hospitalario (hospital, departamentos, salas, médicos, pacientes, historias clínicas y citas) con entidades ricas y bien delimitadas.
2. **Garantizar la integridad de los datos** mediante validación automática en el momento de la creación y de la modificación.
3. **Hacer explícitas y verificables** las reglas de negocio, especialmente las que rigen la programación de citas.
4. **Optimizar la consulta** de información mediante índices de acceso directo (O(1)).
5. **Permitir la persistencia** e interoperabilidad de los datos de citas en un formato estándar (CSV).
6. **Mantener la calidad** del software: código documentado, type hints completos y una suite de pruebas automatizadas que respalde cada regla.

---

## ✅ Objetivos específicos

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

## 📦 Alcance del sistema (qué incluye)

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

## 🚧 Límites del sistema (qué NO incluye)

### Fuera de alcance (funcional)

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

### Restricciones técnicas (límites de la implementación actual)

- **Almacenamiento en memoria:** los datos viven en el proceso; sólo las *citas* se persisten (CSV). No hay base de datos.
- **Sin capa de servicio remota:** no expone API REST ni RPC; el acceso es por la API de las clases (ver nota en `CASOS_DE_USO.md`).
- **Proceso único:** el `threading.Lock` protege la programación de citas, pero el sistema no está diseñado ni probado para alta concurrencia ni para múltiples procesos.
- **Fechas sin zona horaria:** se usa `datetime` *naive* (hora local); no hay manejo de zonas horarias (UTC/timezone-aware).
- **Unicidad de DNI de médico:** se valida a nivel de todo el hospital cuando el departamento ya está vinculado a uno; en caso contrario, sólo dentro del departamento.
- **Invariantes operativos no bloqueantes:** "el hospital/departamento necesita ≥1 departamento/sala" se ofrece como verificación consultable (`esta_operativo()`), no como bloqueo en la construcción.
- **Ejecución como módulo:** debe ejecutarse con `python -m python_hospital.main` desde la raíz del repositorio (imports relativos).

---

## 🧱 Marco tecnológico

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
