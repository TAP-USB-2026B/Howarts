# Módulo 8: Enfermería y atención médica

Índice del módulo. Muestra dónde está cada entregable: requerimientos, épicas con historias de usuario y especificaciones (spec, diseño y tareas).

- **Rama:** `feature/enfermeria` → PR a `devops`
- **Requerimientos, épicas e HU:** Santiago Cardona
- **Especificaciones (OpenSpec):** Jose Otero

## Estructura

```text
Context/modulos/enfermeria/
├── README.md                          ← este índice
├── 1-requerimientos.md                ← 1. Requerimientos: alcance, roles, RF, RNF, modelo de datos, dependencias
└── 2-epicas-historias-usuario.md      ← 2. Épicas, historias de usuario y criterios de aceptación

openspec/changes/agregar-modulo-enfermeria/   ← 3. Especificaciones (OpenSpec)
├── README.md                          ← índice de las especificaciones
├── proposal.md                        ← propuesta: por qué y qué cambia
├── specs/enfermeria/                  ← specs: requisitos y escenarios por capacidad
│   ├── historia-medica/spec.md
│   ├── citas/spec.md
│   ├── atencion-hospitalizacion/spec.md
│   ├── medicamentos/spec.md
│   ├── incapacidades/spec.md
│   ├── reportes-auditoria/spec.md
│   └── control-acceso/spec.md
├── design.md                          ← diseño técnico y dependencias abiertas
└── tasks.md                           ← tareas de implementación
```

| Paso | Documento |
|---|---|
| 1. Requerimientos | [1-requerimientos.md](1-requerimientos.md) |
| 2. Épicas e HU | [2-epicas-historias-usuario.md](2-epicas-historias-usuario.md) |
| 3. Propuesta | [proposal.md](../../../openspec/changes/agregar-modulo-enfermeria/proposal.md) |
| 3. Specs | [specs/enfermeria/](../../../openspec/changes/agregar-modulo-enfermeria/README.md) |
| 3. Diseño | [design.md](../../../openspec/changes/agregar-modulo-enfermeria/design.md) |
| 3. Tareas | [tasks.md](../../../openspec/changes/agregar-modulo-enfermeria/tasks.md) |

## Trazabilidad

| Épica | Historias de usuario | Requerimientos | Spec | Grupos de tareas |
|---|---|---|---|---|
| EP-ENF-01 Historia médica | HU-ENF-01.1, 01.2, 01.3 | RF-ENF-01 a 03, RF-ENF-17 | [historia-medica](../../../openspec/changes/agregar-modulo-enfermeria/specs/enfermeria/historia-medica/spec.md) | 2, 4 |
| EP-ENF-02 Citas médicas | HU-ENF-02.1 a 02.4 | RF-ENF-04 a 06 | [citas](../../../openspec/changes/agregar-modulo-enfermeria/specs/enfermeria/citas/spec.md) | 2, 5 |
| EP-ENF-03 Atención, tratamientos y hospitalización | HU-ENF-03.1 a 03.4 | RF-ENF-07 a 10, RNF-ENF-03 | [atencion-hospitalizacion](../../../openspec/changes/agregar-modulo-enfermeria/specs/enfermeria/atencion-hospitalizacion/spec.md) | 2, 6, 13 (HU-ENF-03.4) |
| EP-ENF-04 Medicamentos y pociones | HU-ENF-04.1 a 04.3 | RF-ENF-11 a 13 | [medicamentos](../../../openspec/changes/agregar-modulo-enfermeria/specs/enfermeria/medicamentos/spec.md) | 2, 7 |
| EP-ENF-05 Incapacidades | HU-ENF-05.1 a 05.3 | RF-ENF-14, RF-ENF-15 | [incapacidades](../../../openspec/changes/agregar-modulo-enfermeria/specs/enfermeria/incapacidades/spec.md) | 2, 8, 13 (HU-ENF-05.2) |
| EP-ENF-06 Reportes y auditoría | HU-ENF-06.1 a 06.3 | RF-ENF-16 a 18 | [reportes-auditoria](../../../openspec/changes/agregar-modulo-enfermeria/specs/enfermeria/reportes-auditoria/spec.md) | 9 |
| Transversal: roles y permisos (§3) | — | RNF-ENF-01, 02, 04 a 07 | [control-acceso](../../../openspec/changes/agregar-modulo-enfermeria/specs/enfermeria/control-acceso/spec.md) | 1, 3, 10, 11, 12 |

## Dependencias abiertas

El módulo depende de **Estudiantes y permisos** (módulo 2 *Estudiantes y profesores*, rama `feature/estudiantes-profesores`). Los requisitos y tareas que lo necesitan quedan **abiertos** hasta que ese módulo se integre en `devops`:

| ID | Qué se necesita | Requisitos abiertos | Tareas |
|---|---|---|---|
| DEP-ENF-01 | Casa asignada a cada jefe de casa | Hospitalización visible para el jefe de casa sin motivo; Alcance de la consulta por profesor y jefe de casa | 13.1, 13.2, 13.3, 13.5 a 13.7 |
| DEP-ENF-02 | Relación profesor–estudiante | Alcance de la consulta por profesor y jefe de casa | 13.4 a 13.7 |

En las specs, los requisitos abiertos llevan la marca `> **Dependencia abierta — Estudiantes y permisos**`. El detalle está en [design.md → Dependencias abiertas](../../../openspec/changes/agregar-modulo-enfermeria/design.md#dependencias-abiertas).
