# Módulo 10 — Eventos, ceremonias y comunicaciones

Índice del módulo: dónde está cada artefacto, desde los requerimientos hasta las tareas.

- **Rama:** `feature/eventos-comunicaciones` → PR a `devops`
- **Requerimientos, épicas e historias de usuario:** Santiago Cardona
- **Especificaciones (OpenSpec):** Jose Otero

## Estructura

```text
Context/modulos/eventos-comunicaciones/
├── README.md                          ← este índice
├── 1-requerimientos.md                ← 1. Requerimientos: alcance, roles, RF, RNF, modelo de datos, dependencias
└── 2-epicas-historias-usuario.md      ← 2. Épicas, historias de usuario y criterios de aceptación

openspec/changes/agregar-modulo-eventos-comunicaciones/   ← 3. Especificaciones
├── README.md
├── proposal.md                        ← por qué y qué cambia
├── specs/eventos/
│   ├── calendario/spec.md
│   ├── ceremonias/spec.md
│   ├── anuncios/spec.md
│   ├── lechuzas/spec.md
│   ├── estados-lectura/spec.md
│   └── permisos-trazabilidad/spec.md  ← requisitos y escenarios (qué)
├── design.md                          ← diseño técnico (cómo) y dependencias abiertas
└── tasks.md                           ← tareas de implementación
```

| Paso | Artefacto | Enlace |
|---|---|---|
| 1 | Requerimientos | [1-requerimientos.md](1-requerimientos.md) |
| 2 | Épicas e historias de usuario | [2-epicas-historias-usuario.md](2-epicas-historias-usuario.md) |
| 3a | Propuesta | [proposal.md](../../../openspec/changes/agregar-modulo-eventos-comunicaciones/proposal.md) |
| 3b | Specs | [specs/eventos/](../../../openspec/changes/agregar-modulo-eventos-comunicaciones/specs/eventos/) |
| 3c | Diseño | [design.md](../../../openspec/changes/agregar-modulo-eventos-comunicaciones/design.md) |
| 3d | Tareas | [tasks.md](../../../openspec/changes/agregar-modulo-eventos-comunicaciones/tasks.md) |

## Trazabilidad

| Épica | Historias de usuario | Requerimientos | Spec(s) | Tareas |
|---|---|---|---|---|
| EP-EVT-01 Calendario escolar | HU-EVT-01.1 a 01.5 | RF-EVT-01 a 06, RF-EVT-08 | [calendario](../../../openspec/changes/agregar-modulo-eventos-comunicaciones/specs/eventos/calendario/spec.md) | 3, 7 (7.6), 9 |
| EP-EVT-02 Ceremonias | HU-EVT-02.1, 02.2 | RF-EVT-07 | [ceremonias](../../../openspec/changes/agregar-modulo-eventos-comunicaciones/specs/eventos/ceremonias/spec.md) | 4 |
| EP-EVT-03 Anuncios institucionales | HU-EVT-03.1 a 03.3 | RF-EVT-09 a 12 | [anuncios](../../../openspec/changes/agregar-modulo-eventos-comunicaciones/specs/eventos/anuncios/spec.md) | 5, 7 (7.6), 9 |
| EP-EVT-04 Lechuzas | HU-EVT-04.1 a 04.6 | RF-EVT-13 a 20, RNF-EVT-03 | [lechuzas](../../../openspec/changes/agregar-modulo-eventos-comunicaciones/specs/eventos/lechuzas/spec.md) | 6, 9 |
| EP-EVT-05 Estados de lectura | HU-EVT-05.1 a 05.3 | RF-EVT-21 a 25 | [estados-lectura](../../../openspec/changes/agregar-modulo-eventos-comunicaciones/specs/eventos/estados-lectura/spec.md) | 7 |
| EP-EVT-06 Permisos y trazabilidad | HU-EVT-06.1, 06.2 | §3, RNF-EVT-01, 02, 04, 05, 07 | [permisos-trazabilidad](../../../openspec/changes/agregar-modulo-eventos-comunicaciones/specs/eventos/permisos-trazabilidad/spec.md) | 1, 2, 8, 9 |

RNF-EVT-06 (interfaz y móvil) se aplica en todas las specs con vistas y en la tarea 8.3.

## Dependencias abiertas

El módulo depende de **Perfiles y permisos**, que entrega el módulo 2 *Estudiantes y profesores* (rama `feature/estudiantes-profesores`). Los requisitos que lo necesitan están marcados en las specs como "Dependencia abierta" y sus tareas están en el grupo 9 de `tasks.md`.

| ID | Qué falta | Specs afectadas |
|---|---|---|
| DEP-EVT-01 | Casa asignada a cada jefe de casa | calendario, anuncios, lechuzas, permisos-trazabilidad |
| DEP-EVT-02 | Año académico del estudiante | calendario |
| DEP-EVT-03 | Relación profesor–estudiante | calendario, anuncios, lechuzas, permisos-trazabilidad |

Detalle del contrato esperado: [design.md › Dependencias abiertas](../../../openspec/changes/agregar-modulo-eventos-comunicaciones/design.md#dependencias-abiertas).
