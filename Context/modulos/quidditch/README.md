# Módulo 7: Quidditch y actividades deportivas

Índice del módulo. Muestra dónde está cada entregable: requerimientos, épicas con historias de usuario y especificaciones (spec, diseño y tareas).

- **Rama:** `feature/quidditch` → PR a `devops`
- **Requerimientos, épicas e HU:** Im-Samuel
- **Especificaciones (OpenSpec):** Im-Samuel, Jhonwawe

## Estructura

```text
Context/modulos/quidditch/
├── README.md                          ← este índice
├── 1-requerimientos.md                ← 1. Requerimientos: alcance, roles, RF, RNF, modelo de datos, dependencias
└── 2-epicas-historias-usuario.md      ← 2. Épicas, historias de usuario y criterios de aceptación

openspec/changes/agregar-modulo-quidditch/   ← 3. Especificaciones (OpenSpec)
├── README.md                          ← índice de las especificaciones
├── proposal.md                        ← propuesta: por qué y qué cambia
├── specs/quidditch/                   ← specs: requisitos y escenarios por capacidad
│   ├── equipos-plantilla/spec.md
│   ├── entrenamientos/spec.md
│   ├── partidos/spec.md
│   ├── estadisticas/spec.md
│   ├── copa-quidditch/spec.md
│   └── control-acceso/spec.md
├── design.md                          ← diseño técnico y dependencias abiertas
└── tasks.md                           ← tareas de implementación
```

| Paso | Documento |
|---|---|
| 1. Requerimientos | [1-requerimientos.md](1-requerimientos.md) |
| 2. Épicas e HU | [2-epicas-historias-usuario.md](2-epicas-historias-usuario.md) |
| 3. Propuesta | [proposal.md](../../../openspec/changes/agregar-modulo-quidditch/proposal.md) |
| 3. Specs | [specs/quidditch/](../../../openspec/changes/agregar-modulo-quidditch/README.md) |
| 3. Diseño | [design.md](../../../openspec/changes/agregar-modulo-quidditch/design.md) |
| 3. Tareas | [tasks.md](../../../openspec/changes/agregar-modulo-quidditch/tasks.md) |

## Trazabilidad

| Épica | Historias de usuario | Requerimientos | Spec | Grupos de tareas |
|---|---|---|---|---|
| EP-QUI-01 Equipos y plantilla | HU-QUI-01.1, 01.2, 01.3, 01.4 | RF-QUI-01 a 05, RNF-QUI-01 | [equipos-plantilla](../../../openspec/changes/agregar-modulo-quidditch/specs/quidditch/equipos-plantilla/spec.md) | 2, 4 |
| EP-QUI-02 Entrenamientos | HU-QUI-02.1, 02.2, 02.3 | RF-QUI-06, RF-QUI-07 | [entrenamientos](../../../openspec/changes/agregar-modulo-quidditch/specs/quidditch/entrenamientos/spec.md) | 2, 5 |
| EP-QUI-03 Partidos y resultados | HU-QUI-03.1, 03.2, 03.3 | RF-QUI-08 a 11 | [partidos](../../../openspec/changes/agregar-modulo-quidditch/specs/quidditch/partidos/spec.md) | 2, 6 |
| EP-QUI-04 Estadísticas y Copa | HU-QUI-04.1, 04.2 | RF-QUI-12, RF-QUI-13, RNF-QUI-04 | [estadisticas](../../../openspec/changes/agregar-modulo-quidditch/specs/quidditch/estadisticas/spec.md), [copa-quidditch](../../../openspec/changes/agregar-modulo-quidditch/specs/quidditch/copa-quidditch/spec.md) | 2, 7, 8 |
| Transversal: roles y permisos | — | RNF-QUI-02, 03, 05 a 07 | [control-acceso](../../../openspec/changes/agregar-modulo-quidditch/specs/quidditch/control-acceso/spec.md) | 1, 3, 9, 10, 11 |

## Dependencias abiertas

El módulo depende de **Estudiantes y permisos** (módulo 2 *Estudiantes y profesores*, rama `feature/estudiantes-profesores`). Los requisitos y tareas que lo necesitan quedan **abiertos** hasta que ese módulo se integre en `devops`:

| ID | Qué se necesita | Requisitos abiertos | Tareas |
|---|---|---|---|
| DEP-QUI-01 | Casa asignada a cada jefe de casa | Programación de partidos por el Jefe de Casa con validación de su casa | 12.1, 12.2, 12.3 |
