# Módulo 2 — Estudiantes y profesores

| Campo | Valor |
|---|---|
| Rama | `feature/estudiantes-profesores` |
| App Django | `perfiles` |
| Responsable (P) | Im-Samuel |
| Colaborador (C) | kynalil |
| Orden de integración | 1 (primero) |
| Dependencia | Autenticación y RBAC existentes |

## Estructura

```
Context/modulos/estudiantes-profesores/
├── README.md                        ← este archivo
├── 1-requerimientos.md              ← RF-ESP-01..10, RNF-ESP-01..05
└── 2-epicas-historias-usuario.md    ← EP-ESP-01..04

openspec/changes/agregar-modulo-estudiantes-profesores/
├── proposal.md
├── design.md
├── tasks.md
└── specs/estudiantes-profesores/
    ├── perfil-estudiante/spec.md
    ├── perfil-profesor/spec.md
    ├── jefe-de-casa/spec.md
    ├── busqueda-filtros/spec.md
    └── control-acceso/spec.md
```

## Trazabilidad épicas → specs

| Épica | Spec de capacidad |
|---|---|
| EP-ESP-01 Perfiles de estudiante | `perfil-estudiante` |
| EP-ESP-02 Perfiles de profesor | `perfil-profesor` |
| EP-ESP-03 Jefe de casa | `jefe-de-casa` |
| EP-ESP-04 Búsqueda y filtros | `busqueda-filtros` |
| Transversal | `control-acceso` |

## Dependencias abiertas

| ID | Descripción | Módulo origen |
|---|---|---|
| DEP-ESP-01 | Cursos y materias asignadas a cada profesor | Módulo 3 — Académico |
