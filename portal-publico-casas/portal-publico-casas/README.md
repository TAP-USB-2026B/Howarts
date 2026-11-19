# Módulo 1: Portal público y casas

Índice del módulo. Reúne los requerimientos, las épicas con historias de usuario y los issues de implementación. Las especificaciones verificables, el diseño técnico y las tareas viven en [`openspec/changes/openspec/`](../../openspec/changes/openspec/README.md).

- **Rama:** `feature/portal-publico-casas` (creada desde `devops`) → PR a `devops`
- **Responsables sugeridos:** `Fernanda32k`, `violetav248`
- **Dependencia:** plataforma base para el enlace de inicio de sesión; puede desarrollarse en paralelo con datos estáticos
- **Fuente:** `Context/modulos.md` §1; base existente `landing.html`, `house_detail.html`, `HOUSE_DATA` y recursos de `static/`
- **Convenciones:** estructura documental y flujo `spec-driven` tomados de la rama de referencia; sin contenido funcional de esa rama

## Estructura

```text
portal-publico-casas/portal-publico-casas/
├── README.md                          ← este índice y la trazabilidad
├── 1-requerimientos.md                ← RF-PC / RNF-PC, alcance y fuente de datos
├── 2-epicas-historias-usuario.md      ← EP-PC, HU-PC y criterios de aceptación
└── 3-issues.md                        ← ISS-PC-01 a 05: bloques de implementación

openspec/changes/openspec/
├── README.md                          ← índice de especificaciones
├── proposal.md                        ← por qué y qué cambia
├── specs/portal-publico-casas/        ← requisitos y escenarios por capacidad
│   ├── landing-y-navegacion/spec.md
│   ├── secciones-institucionales/spec.md
│   ├── casas/spec.md
│   └── interfaz-y-contenido/spec.md
├── design.md                          ← responsabilidad de cada componente técnico
└── tasks.md                           ← tareas derivadas de los issues
```

La carpeta `portal-publico-casas/` se mantiene en la raíz del repositorio, fuera de `Context/`.

| Paso | Documento |
|---|---|
| 1. Requerimientos | [1-requerimientos.md](1-requerimientos.md) |
| 2. Épicas e historias de usuario | [2-epicas-historias-usuario.md](2-epicas-historias-usuario.md) |
| 3. Issues | [3-issues.md](3-issues.md) |
| 4. Propuesta | [proposal.md](../../openspec/changes/openspec/proposal.md) |
| 4. Specs | [specs/portal-publico-casas/](../../openspec/changes/openspec/README.md) |
| 4. Diseño | [design.md](../../openspec/changes/openspec/design.md) |
| 4. Tareas | [tasks.md](../../openspec/changes/openspec/tasks.md) |

## Trazabilidad

| Épica | Historias de usuario | Requerimientos | Spec | Issues | Grupos de tareas |
|---|---|---|---|---|---|
| EP-PC-01 Portal público y navegación | HU-PC-01.1, 01.2, 01.3 | RF-PC-01, RF-PC-10, RF-PC-12, RNF-PC-02 | [landing-y-navegacion](../../openspec/changes/openspec/specs/portal-publico-casas/landing-y-navegacion/spec.md) | ISS-PC-01 | 1 |
| EP-PC-02 Contenido institucional | HU-PC-02.1 a 02.6 | RF-PC-02, RF-PC-03, RF-PC-05, RF-PC-06, RF-PC-07, RF-PC-08 | [secciones-institucionales](../../openspec/changes/openspec/specs/portal-publico-casas/secciones-institucionales/spec.md) | ISS-PC-02 | 2 |
| EP-PC-03 Casas | HU-PC-03.1, 03.2, 03.3 | RF-PC-04, RF-PC-09, RNF-PC-05 | [casas](../../openspec/changes/openspec/specs/portal-publico-casas/casas/spec.md) | ISS-PC-03 (HU-03.1, 03.2); ISS-PC-01 (HU-03.3) | 3; 1 |
| EP-PC-04 Interfaz y contenido | HU-PC-04.1, 04.2, 04.3 | RF-PC-11, RNF-PC-01, RNF-PC-03, RNF-PC-04, RNF-PC-06, RNF-PC-07, RNF-PC-08 | [interfaz-y-contenido](../../openspec/changes/openspec/specs/portal-publico-casas/interfaz-y-contenido/spec.md) | ISS-PC-04, ISS-PC-05 | 4, 5 |
| Transversal: integración con la base | HU-PC-01.3 | RF-PC-12, RNF-PC-05, RNF-PC-06 | [landing-y-navegacion](../../openspec/changes/openspec/specs/portal-publico-casas/landing-y-navegacion/spec.md) | ISS-PC-01, ISS-PC-05 | 1, 5 |

La cadena completa es: **RF/RNF → EP/HU → Spec → ISS → Tarea**. Cada documento cita el identificador del anterior; no hay documentos aislados.

## Dependencias

| ID | Dependencia | Estado |
|---|---|---|
| DEP-PC-01 | Enlace de inicio de sesión ya existente (`login` en `Howarts_app/Howarts_app/urls.py`). No se crea ni se modifica el flujo de autenticación. | Disponible en la base; el portal solo enlaza la ruta. |
| DEP-PC-02 | Datos estáticos de casas en `HOUSE_DATA` y escudos en `static/images/`. | Disponible en la base. |

No hay dependencias abiertas hacia otros módulos. Según `Context/modulos.md` §11, Admisiones depende de este portal; ese módulo no se implementa aquí.
