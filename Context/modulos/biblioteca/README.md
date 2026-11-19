# Módulo 6 — Biblioteca y sección restringida

| Campo | Valor |
|---|---|
| Rama | `feature/biblioteca` |
| App Django | `biblioteca` |
| Responsable (P) | AleSalTovar |
| Colaborador (C) | Im-Samuel |
| Orden de integración | 5 |
| Dependencia | Estudiantes y permisos existentes (Módulo 2) |

## Estructura

```
Context/modulos/biblioteca/
├── README.md                        ← este archivo
├── 1-requerimientos.md              ← RF-BIB-01..09, RNF-BIB-01..06
└── 2-epicas-historias-usuario.md    ← EP-BIB-01..05

openspec/changes/agregar-modulo-biblioteca/
├── proposal.md
├── design.md
├── tasks.md
└── specs/biblioteca/
    ├── catalogo/spec.md
    ├── prestamos/spec.md
    ├── reservas/spec.md
    ├── multas/spec.md
    ├── seccion-restringida/spec.md
    └── control-acceso/spec.md
```

## Trazabilidad épicas → specs

| Épica | Spec de capacidad |
|---|---|
| EP-BIB-01 Catálogo y ejemplares | `catalogo` |
| EP-BIB-02 Préstamos y devoluciones | `prestamos` |
| EP-BIB-03 Reservas | `reservas` |
| EP-BIB-04 Multas | `multas` |
| EP-BIB-05 Sección restringida | `seccion-restringida` |
| Transversal | `control-acceso` |

## Dependencias abiertas

| ID | Descripción | Módulo origen |
|---|---|---|
| DEP-BIB-01 | Casa del Jefe de Casa para filtros de sección restringida | Módulo 2 — Estudiantes y profesores |
