# Módulo 3: Gestión académica

Índice del módulo. Muestra dónde está cada entregable: requerimientos, épicas con historias de usuario, issues y especificaciones (proposal, specs, diseño y tareas).

- **Rama:** `feature/academico` → PR a `devops`
- **Requerimientos, épicas, HU e issues:** Fernanda32k
- **Especificaciones (OpenSpec):** Fernanda32k
- **Colaborador:** violetav248
- **App Django sugerida:** `academics` (`Context/especificacion.md` §20)
- **Fase del MVP:** Fase 1

## Qué cubre el módulo

Las materias obligatorias y optativas del colegio, los cursos de cada año con su docente responsable, el horario semanal de clases, la asistencia por sesión, las calificaciones en la escala mágica (S, EE, A, I, D, T) y el seguimiento del plan de siete años con el historial académico del estudiante.

No cubre los exámenes TIMO y ÉXTASIS (módulo 4), los puntos de las casas (módulo 5), ni el dashboard analítico (módulo 12): este módulo entrega los datos que esos módulos consumen.

## Estructura

```text
Context/modulos/academico/
├── README.md                          ← este índice
├── 1-requerimientos.md                ← 1. Requerimientos: alcance, roles, RF, RNF, modelo de datos, dependencias
├── 2-epicas-historias-usuario.md      ← 2. Épicas, historias de usuario y criterios de aceptación
└── 3-issues.md                        ← 4. Issues, con su enlace a los grupos de tareas

openspec/changes/agregar-modulo-academico/   ← 3. Especificaciones (OpenSpec)
├── README.md                          ← índice de las especificaciones
├── proposal.md                        ← propuesta: por qué y qué cambia
├── specs/academico/                   ← specs: requisitos y escenarios por capacidad
│   ├── materias/spec.md
│   ├── cursos-docentes/spec.md
│   ├── horarios/spec.md
│   ├── asistencia/spec.md
│   ├── calificaciones/spec.md
│   ├── plan-siete-anios/spec.md
│   └── control-acceso/spec.md
├── design.md                          ← diseño técnico y dependencias abiertas
└── tasks.md                           ← 4. Tareas de implementación (grupos 1 a 13)
```

| Paso | Documento |
|---|---|
| 1. Requerimientos | [1-requerimientos.md](1-requerimientos.md) |
| 2. Épicas e HU | [2-epicas-historias-usuario.md](2-epicas-historias-usuario.md) |
| 3. Propuesta | [proposal.md](../../../openspec/changes/agregar-modulo-academico/proposal.md) |
| 3. Specs | [specs/academico/](../../../openspec/changes/agregar-modulo-academico/README.md) |
| 3. Diseño | [design.md](../../../openspec/changes/agregar-modulo-academico/design.md) |
| 4. Issues | [3-issues.md](3-issues.md) |
| 4. Tareas | [tasks.md](../../../openspec/changes/agregar-modulo-academico/tasks.md) |

## Trazabilidad

| Épica | Historias de usuario | Requerimientos | Spec | Issues | Grupos de tareas |
|---|---|---|---|---|---|
| EP-ACA-01 Materias y plan de estudios | HU-ACA-01.1, 01.2, 01.3 | RF-ACA-01 a 03, RNF-ACA-05 | [materias](../../../openspec/changes/agregar-modulo-academico/specs/academico/materias/spec.md) | ISS-ACA-04 | 2, 4 |
| EP-ACA-02 Cursos y asignación de docentes | HU-ACA-02.1, 02.2, 02.3, 02.4 | RF-ACA-04 a 07 | [cursos-docentes](../../../openspec/changes/agregar-modulo-academico/specs/academico/cursos-docentes/spec.md) | ISS-ACA-05 | 2, 5 |
| EP-ACA-03 Horarios de clase | HU-ACA-03.1, 03.2, 03.3 | RF-ACA-08 a 10, RF-ACA-24, RNF-ACA-08 | [horarios](../../../openspec/changes/agregar-modulo-academico/specs/academico/horarios/spec.md) | ISS-ACA-06 | 2, 6 |
| EP-ACA-04 Asistencia | HU-ACA-04.1, 04.2, 04.3 | RF-ACA-11 a 13, RNF-ACA-09 | [asistencia](../../../openspec/changes/agregar-modulo-academico/specs/academico/asistencia/spec.md) | ISS-ACA-07 | 2, 7 |
| EP-ACA-05 Calificaciones | HU-ACA-05.1, 05.2, 05.3, 05.4, 05.5 | RF-ACA-14 a 19, RNF-ACA-02 | [calificaciones](../../../openspec/changes/agregar-modulo-academico/specs/academico/calificaciones/spec.md) | ISS-ACA-08 | 2, 8 |
| EP-ACA-06 Seguimiento y plan de siete años | HU-ACA-06.1, 06.2, 06.3, 06.4 | RF-ACA-20 a 23, RNF-ACA-04, RNF-ACA-05 | [plan-siete-anios](../../../openspec/changes/agregar-modulo-academico/specs/academico/plan-siete-anios/spec.md) | ISS-ACA-09 | 2, 9 |
| Transversal: roles y permisos | — | RNF-ACA-01, RNF-ACA-03, RNF-ACA-06, RNF-ACA-07 | [control-acceso](../../../openspec/changes/agregar-modulo-academico/specs/academico/control-acceso/spec.md) | ISS-ACA-01, ISS-ACA-03, ISS-ACA-10, ISS-ACA-12 | 1, 3, 10, 11, 13 |

## Escala de calificaciones

La del colegio (`Context/especificacion.md` §10), con un único punto de conversión en el código (RNF-ACA-02):

| Escala | Significado | Equivalente numérico | Aprueba |
|---|---|---|---|
| S | Sobresaliente | 95–100 | Sí |
| EE | Excede Expectativas | 85–94 | Sí |
| A | Aceptable | 70–84 | Sí |
| I | Insatisfactorio | 60–69 | No |
| D | Desagradable | 40–59 | No |
| T | Troll | 0–39 | No |

## Dependencias abiertas

El módulo depende de **Estudiantes y profesores** (módulo 2, rama `feature/estudiantes-profesores`). Los requisitos y tareas que lo necesitan quedan **abiertos** hasta que ese módulo se integre en `devops`:

| ID | Qué se necesita | Requisitos abiertos | Issue | Tareas |
|---|---|---|---|---|
| DEP-ACA-01 | Año académico del estudiante (1 a 7) | Matrícula automática en obligatorias, elección de optativas desde Tercer Año, promoción de año | ISS-ACA-11 | 12.1, 12.2, 12.5 |
| DEP-ACA-02 | Perfil docente y materias que puede impartir | Validación del docente responsable del curso | ISS-ACA-11 | 12.3, 12.5 |
| DEP-ACA-03 | Casa asignada a cada jefe de casa | Seguimiento del rendimiento limitado a su casa | ISS-ACA-11 | 12.4, 12.5 |

El módulo 4 (Exámenes TIMO y ÉXTASIS) depende a su vez de este módulo: consume el historial de notas finales a través de un único punto de solo lectura (RF-ACA-23).

## Validar las especificaciones

```bash
openspec validate agregar-modulo-academico --strict
```
