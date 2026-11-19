# Módulo 9: Conserjería, instalaciones y disciplina

Índice de requerimientos, épicas e historias de usuario y especificaciones OpenSpec para el módulo asignado.

- **Rama:** `feature/conserjeria-instalaciones` (desde `devops`) → PR a `devops`
- **Responsable indicado en la asignación:** Es-moran
- **Colaboradores indicados:** Miguel Ángel y Nicolas Navarro
- **Orden de integración:** 5 (Eventos y comunicaciones aparece con orden 6)
- **Fuentes funcionales:** `Conserjería, Instalaciones y Disciplinaa.md`, `Context/modulos.md`, `Context/especificacion.md`, `Context/usuarios.md`, `Context/entorno.md`, `Context/UX-es.md` y `README.md`

## Estructura

```text
Context/modulos/conserjeria/
├── README.md
├── 1-requerimientos.md
└── 2-epicas-historias-usuario.md

openspec/changes/agregar-modulo-conserjeria/
├── README.md
├── proposal.md
├── design.md
├── tasks.md
└── specs/conserjeria/
    ├── instalaciones/spec.md
    ├── incidencias-mantenimiento/spec.md
    ├── disciplina/spec.md
    └── control-acceso/spec.md
```

## Flujo de lectura

| Paso | Documento |
|---|---|
| 1. Contexto, alcance, RF/RNF y datos | [1-requerimientos.md](1-requerimientos.md) |
| 2. Épicas, historias y aceptación | [2-epicas-historias-usuario.md](2-epicas-historias-usuario.md) |
| 3. Propuesta OpenSpec | [proposal.md](../../../openspec/changes/agregar-modulo-conserjeria/proposal.md) |
| 3. Especificaciones por capacidad | [README OpenSpec](../../../openspec/changes/agregar-modulo-conserjeria/README.md) |
| 3. Diseño y dependencias abiertas | [design.md](../../../openspec/changes/agregar-modulo-conserjeria/design.md) |
| 3. Tareas de implementación | [tasks.md](../../../openspec/changes/agregar-modulo-conserjeria/tasks.md) |

## Trazabilidad

| Épica | Historias | Requerimientos | Especificación | Grupo de tareas |
|---|---|---|---|---|
| EP-CON-01 Instalaciones y disponibilidad | HU-CON-01.1–01.7 | RF-INS-01–07 | [instalaciones](../../../openspec/changes/agregar-modulo-conserjeria/specs/conserjeria/instalaciones/spec.md) | 2, 4 |
| EP-CON-02 Incidencias y mantenimiento | HU-CON-02.1–02.10 | RF-INC-01–10 | [incidencias-mantenimiento](../../../openspec/changes/agregar-modulo-conserjeria/specs/conserjeria/incidencias-mantenimiento/spec.md) | 2, 5 |
| EP-CON-03 Disciplina | HU-CON-03.1–03.10 | RF-DIS-01–10 | [disciplina](../../../openspec/changes/agregar-modulo-conserjeria/specs/conserjeria/disciplina/spec.md) | 2, 6 |
| Transversal: acceso y privacidad | — | RNF-CON-01–05 | [control-acceso](../../../openspec/changes/agregar-modulo-conserjeria/specs/conserjeria/control-acceso/spec.md) | 1, 3, 7 |

## Dependencias abiertas

La asignación declara dependencias de **Permisos, Estudiantes y Eventos**. La sanción de descuento también solicita integración con **Puntos**. Se mantienen abiertas hasta integrar los contratos correspondientes en `devops`:

| ID | Dato/contrato requerido | Requisitos afectados | Tareas |
|---|---|---|---|
| DEP-CON-01 | Roles institucionales y permisos por grupo | Matriz completa de acceso | 1.1, 3.1, 7.1 |
| DEP-CON-02 | Identidad y casa del estudiante; casa asignada al Jefe de Casa | Reportes y alcance disciplinario por casa | 2.4, 6.2, 7.2 |
| DEP-CON-03 | Consulta de disponibilidad de espacios desde Eventos | RF-INS-07, RF-INC-09 | 4.5, 7.3 |
| DEP-CON-04 | Solicitud transaccional de descuento en Puntos | RF-DIS-05 | 6.4, 7.4 |
| DEP-CON-05 | Servicio institucional de notificaciones | RF-INC-10, RF-DIS-10 | 5.6, 6.5, 7.5 |

Las especificaciones distinguen el comportamiento esperado de las dependencias pendientes para que la implementación no invente APIs ni permisos.
