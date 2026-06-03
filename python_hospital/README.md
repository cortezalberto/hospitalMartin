# Sistema de Gestión Hospitalaria - Python

Sistema completo de gestión hospitalaria refactorizado desde Java a Python, manteniendo la misma arquitectura y cumpliendo todas las historias de usuario.

## 📋 Descripción

Este sistema implementa un modelo completo para la administración de citas médicas, pacientes, médicos y departamentos hospitalarios utilizando Python 3.8+.

### Características Principales

- ✅ Gestión integral de entidades hospitalarias (Hospital, Departamentos, Médicos, Pacientes, Salas)
- ✅ Sistema de citas médicas con validaciones de negocio complejas
- ✅ Persistencia de datos en formato CSV
- ✅ Arquitectura preparada para concurrencia (thread-safe)
- ✅ Patrones de diseño: Service, Strategy (Enums), Template Method (Herencia)
- ✅ Validaciones exhaustivas y manejo robusto de errores

## 🏗️ Arquitectura del Proyecto

```
python_hospital/
├── entidades/              # Capa de dominio
│   ├── __init__.py
│   ├── tipo_sangre.py      # Enum de tipos sanguíneos
│   ├── especialidad_medica.py  # Enum de especialidades
│   ├── estado_cita.py      # Enum de estados de cita
│   ├── matricula.py        # Validación de matrículas
│   ├── persona.py          # Clase abstracta base
│   ├── paciente.py         # Hereda de Persona
│   ├── medico.py           # Hereda de Persona
│   ├── historia_clinica.py # Registro médico
│   ├── sala.py             # Espacios físicos
│   ├── departamento.py     # Organización por especialidades
│   ├── hospital.py         # Entidad principal
│   └── cita.py             # Citas médicas con serialización
│
├── servicio/               # Capa de lógica de negocio
│   ├── __init__.py
│   ├── cita_exception.py   # Excepción personalizada
│   ├── cita_service.py     # Interface del servicio (Protocol)
│   └── cita_manager.py     # Implementación del servicio
│
├── main.py                 # Punto de entrada y demostración
├── requirements.txt        # Dependencias (Pydantic 2.x)
└── README.md               # Este archivo
```

## 🚀 Instalación y Ejecución

### Requisitos

- Python 3.8 o superior
- **Pydantic 2.x** (las entidades son modelos Pydantic)

```bash
pip install -r requirements.txt
```

### Ejecución

```bash
# Desde la raíz del repositorio (la carpeta que contiene a python_hospital/)
python -m python_hospital.main
```

> ⚠️ El paquete usa imports relativos, así que se ejecuta como módulo (`-m`).
> `cd python_hospital && python main.py` falla con
> `ImportError: attempted relative import with no known parent package`.

### Tests

```bash
python -m pytest   # desde la raíz; configuración en pyproject.toml
```

### Salida Esperada

El programa ejecuta automáticamente:

1. ✅ Inicialización de Hospital Central con 3 departamentos
2. ✅ Registro de 3 médicos especialistas
3. ✅ Registro de 3 pacientes con historias clínicas
4. ✅ Programación de 3 citas médicas
5. ✅ Consultas del sistema (departamentos, personal, citas)
6. ✅ Guardado/carga de citas en CSV
7. ✅ Validaciones de reglas de negocio (errores controlados)
8. ✅ Estadísticas finales del sistema

## 📚 Documentación de Entidades

### Enumeraciones

- **TipoSangre**: A+, A-, B+, B-, AB+, AB-, O+, O-
- **EspecialidadMedica**: Cardiología, Pediatría, Traumatología, etc. (12 especialidades)
- **EstadoCita**: PROGRAMADA, EN_CURSO, COMPLETADA, CANCELADA, NO_ASISTIO

### Clases Principales

#### Persona (Abstracta)
- Clase base para Medico y Paciente
- Atributos: nombre, apellido, dni (7-8 dígitos), fecha_nacimiento, tipo_sangre
- Validaciones automáticas con Pydantic (`Field`, `@field_validator`)

#### Paciente
- Hereda de Persona
- Atributos adicionales: telefono, direccion, historia_clinica
- Historia clínica generada automáticamente (formato HC-{DNI}-{AÑO})

#### Medico
- Hereda de Persona
- Atributos adicionales: matricula (MP-NNNNNN), especialidad, departamento

#### Hospital
- Entidad contenedora principal
- Gestiona departamentos y pacientes
- Relaciones bidireccionales

#### Departamento
- Organización por especialidad médica
- Validación de especialidades compatibles para médicos
- Gestiona médicos y salas

#### Sala
- Espacios físicos para consultas
- Pertenece a un departamento exclusivo

#### Cita
- Vincula paciente, médico y sala
- Validaciones: fecha futura, costo positivo
- Serialización/deserialización CSV

### Capa de Servicios

#### CitaManager
- Implementa CitaService
- Validaciones completas de negocio
- Indexación triple (paciente, médico, sala) para consultas O(1)
- Thread-safe con locks
- Persistencia CSV

## 🔍 Validaciones Implementadas

### Reglas de Negocio

1. **Validación Temporal** [HU-07]
   - No se pueden programar citas en el pasado
   - El costo debe ser positivo (> 0)

2. **Validación de Disponibilidad** [HU-08]
   - Mínimo 2 horas entre citas del mismo médico
   - Mínimo 2 horas entre citas en la misma sala

3. **Validación de Especialidades** [HU-09]
   - La especialidad del médico debe coincidir con el departamento de la sala

4. **Validación de Datos**
   - DNI: 7-8 dígitos
   - Matrícula: formato MP-NNNNNN (4-6 dígitos)
   - Campos obligatorios no nulos ni vacíos

## 💾 Persistencia de Datos

### Formato CSV

```
DNI_Paciente,DNI_Medico,Numero_Sala,FechaHora,Costo,Estado,Observaciones
```

**Ejemplo:**
```csv
11111111,12345678,CARD-101,2025-09-30T10:00:00,150000.00,COMPLETADA,Paciente con antecedentes de hipertensión
```

### Uso

```python
# Guardar citas
cita_manager.guardar_citas("citas_hospital.csv")

# Cargar citas
cita_manager.cargar_citas(
    "citas_hospital.csv",
    pacientes_map,  # Dict[str, Paciente]
    medicos_map,    # Dict[str, Medico]
    salas_map       # Dict[str, Sala]
)
```

## 🧪 Pruebas de Validación

El sistema incluye pruebas automáticas que verifican:

- ❌ Rechazo de citas en el pasado
- ❌ Rechazo de costos negativos o cero
- ❌ Rechazo de especialidades incompatibles
- ✅ Aceptación de citas válidas

## 📊 Complejidad

- **Programar Cita**: O(n) donde n = citas existentes del médico/sala
- **Consultar Citas**: O(1) gracias a indexación por entidad
- **Guardar/Cargar CSV**: O(n) donde n = total de citas

## 🎯 Historias de Usuario Implementadas

| ID | Historia de Usuario | Estado |
|----|---------------------|--------|
| HU-01 | Gestión de Hospital | ✅ |
| HU-02 | Gestión de Departamentos | ✅ |
| HU-03 | Registro de Médicos | ✅ |
| HU-04 | Registro de Pacientes | ✅ |
| HU-05 | Historia Clínica | ✅ |
| HU-06 | Gestión de Salas | ✅ |
| HU-07 | Programación de Citas | ✅ |
| HU-08 | Validación de Disponibilidad | ✅ |
| HU-09 | Validación de Especialidades | ✅ |
| HU-10 | Consulta de Citas | ✅ |
| HU-11 | Persistencia de Datos | ✅ |
| HU-12 | Gestión de Estados de Cita | ✅ |

## 🔄 Diferencias con la Versión Java

### Ventajas de Python

1. **Sintaxis más concisa**: Menos boilerplate code
2. **Pydantic**: Validación declarativa y reemplazo del boilerplate de Lombok
3. **Type hints**: Documentación de tipos integrada
4. **Duck typing**: Mayor flexibilidad sin sacrificar claridad
5. **Protocols**: Interfaces más pythónicas que Java interfaces

### Equivalencias

| Java | Python |
|------|--------|
| `final` (atributos) | `model_config = ConfigDict(frozen=True)` (Pydantic) |
| `Objects.requireNonNull()` | `Field(...)` + `@field_validator` (Pydantic) |
| `Collections.unmodifiableList()` | `.copy()` en getters |
| `ConcurrentHashMap` | `dict` + `threading.Lock` |
| `BigDecimal` | `decimal.Decimal` |
| `LocalDateTime` | `datetime.datetime` |
| Lombok `@Data` | Pydantic `BaseModel` |

## 🛠️ Patrones de Diseño

### Implementados

1. **Service Pattern**: CitaService (Protocol) + CitaManager
2. **Strategy Pattern**: Enums con comportamiento encapsulado
3. **Template Method**: Persona como clase abstracta
4. **Manager Pattern**: CitaManager como coordinador central

### Principios SOLID

- **S**ingle Responsibility: Cada clase tiene una responsabilidad clara
- **O**pen/Closed: Enums permiten extensión sin modificación
- **L**iskov Substitution: Paciente y Medico sustituyen a Persona
- **I**nterface Segregation: CitaService define contrato específico
- **D**ependency Inversion: CitaManager depende de abstracciones

## 📝 Licencia

Sistema académico para demostración de arquitectura y patrones de diseño.

## 👨‍💻 Autor

Refactorización Python del sistema Java original.
Sistema de Gestión Hospitalaria - 2025