# Issues propuestos — Exámenes ÉXTASIS

> Convención: títulos `[exámenes] ...`

## Issue EXT-001 — Modelo de datos y migraciones ÉXTASIS

**Tipo:** Feature  
**Prioridad:** Alta  
**Épica:** EP-EXT-01  
**Etiquetas:** `backend`, `database`, `extasis`, `migration`

### Descripción

Crear o integrar las entidades ÉXTASIS para convocatorias, materias, requisitos, inscripciones, resultados, profesiones y certificados.

### Historias relacionadas

- HU-EXT-001
- HU-EXT-002
- HU-EXT-013
- HU-EXT-018
- HU-EXT-022

### Criterios

- reutiliza conceptos comunes con TIMO;
- evita duplicar inscripciones o resultados;
- incluye índices y unicidad;
- migra y revierte correctamente.

---

## Issue EXT-002 — Administración de convocatorias ÉXTASIS

**Tipo:** Feature  
**Prioridad:** Alta  
**Épica:** EP-EXT-01  
**Etiquetas:** `feature`, `extasis`, `rbac`, `frontend`

### Descripción

Permitir crear y gestionar convocatorias ÉXTASIS, materias, requisitos y ciclo de estados.

### Historias relacionadas

- HU-EXT-001
- HU-EXT-002
- HU-EXT-003

### Criterios

- fecha y modalidad configurables;
- requisitos configurables;
- estados definidos;
- modificación posterior a publicación auditada.

---

## Issue EXT-003 — Elegibilidad e inscripción ÉXTASIS

**Tipo:** Feature  
**Prioridad:** Alta  
**Épica:** EP-EXT-02  
**Etiquetas:** `feature`, `extasis`, `validation`, `timo`

### Descripción

Validar séptimo año, habilitación TIMO, materia, período y requisitos adicionales antes de inscribir.

### Historias relacionadas

- HU-EXT-004
- HU-EXT-005
- HU-EXT-006

### Criterios

- todas las reglas aplicadas;
- duplicidad rechazada;
- motivos específicos;
- estados de inscripción definidos.

---

## Issue EXT-004 — Gestión de inscritos ÉXTASIS

**Tipo:** Feature  
**Prioridad:** Media  
**Épica:** EP-EXT-02  
**Etiquetas:** `feature`, `extasis`, `professor`

### Descripción

Permitir consultar inscritos, preparar tribunales y administrar estados académicos.

### Historias relacionadas

- HU-EXT-007
- HU-EXT-008

### Criterios

- profesor solo consulta materias asignadas;
- listados disponibles;
- cancelación con motivo;
- reasignación autorizada;
- cambios auditados.

---

## Issue EXT-005 — Registro y cálculo de resultados ÉXTASIS

**Tipo:** Feature  
**Prioridad:** Alta  
**Épica:** EP-EXT-03  
**Etiquetas:** `feature`, `extasis`, `calculation`, `tests`

### Descripción

Registrar puntajes teóricos y prácticos, calcular la nota oficial y determinar aprobación.

### Historias relacionadas

- HU-EXT-009
- HU-EXT-010
- HU-EXT-011
- HU-EXT-012

### Criterios

- puntajes `0–100`;
- pesos centralizados;
- escala `S/EE/A/I/D/T`;
- aprobación según mínima configurada;
- publicación bloqueada si está incompleto.

---

## Issue EXT-006 — Trayectorias profesionales ÉXTASIS

**Tipo:** Feature  
**Prioridad:** Media  
**Épica:** EP-EXT-04  
**Etiquetas:** `feature`, `extasis`, `professional-path`, `domain`

### Descripción

Configurar profesiones y materias requeridas, calcular elegibilidad y mostrar materias aprobadas y pendientes.

### Historias relacionadas

- HU-EXT-013
- HU-EXT-014
- HU-EXT-015

### Criterios

- requisitos almacenados como datos;
- estados elegible, pendiente y no elegible;
- recalculo solo con resultados publicados;
- revisión externa señalada cuando aplique.

---

## Issue EXT-007 — Publicación y certificado ÉXTASIS

**Tipo:** Feature  
**Prioridad:** Alta  
**Épica:** EP-EXT-05  
**Etiquetas:** `feature`, `extasis`, `certificate`, `audit`

### Descripción

Validar y publicar resultados, mostrar historial propio y generar certificados digitales vinculados.

### Historias relacionadas

- HU-EXT-016
- HU-EXT-017
- HU-EXT-018

### Criterios

- publicación autorizada y completa;
- consulta privada del estudiante;
- certificado basado en resultado publicado;
- resultado original inmutable.

---

## Issue EXT-008 — Reportes ÉXTASIS

**Tipo:** Feature  
**Prioridad:** Media  
**Épica:** EP-EXT-06  
**Etiquetas:** `reports`, `extasis`, `frontend`

### Descripción

Crear reportes de convocatorias, aprobados, distribución, promedios, elegibilidad y graduación próxima.

### Historias relacionadas

- HU-EXT-019
- HU-EXT-020
- HU-EXT-021

### Criterios

- filtros por año y materia;
- distribución completa;
- promedios por materia y casa;
- datos persistidos;
- permisos por rol y casa.

---

## Issue EXT-009 — Auditoría y RBAC ÉXTASIS

**Tipo:** Security  
**Prioridad:** Alta  
**Épica:** EP-EXT-07  
**Etiquetas:** `security`, `rbac`, `audit`, `extasis`

### Descripción

Aplicar permisos por rol y mantener trazabilidad completa de convocatorias, inscripciones y resultados.

### Historias relacionadas

- HU-EXT-022
- HU-EXT-023

### Criterios

- permisos por rol en vistas y servicios;
- Jefe de Casa limitado a su casa;
- estudiante limitado a sus datos;
- responsable y fecha registrados.

---

## Issue EXT-010 — Pruebas críticas ÉXTASIS

**Tipo:** Testing  
**Prioridad:** Alta  
**Épica:** EP-EXT-01 a EP-EXT-07  
**Etiquetas:** `tests`, `django`, `extasis`, `quality`

### Descripción

Crear pruebas de elegibilidad, calificación, publicación, profesionales, certificados y permisos.

### Criterios

- séptimo año y requisitos TIMO;
- inscripción duplicada;
- seis rangos de calificación;
- profesor no autorizado;
- publicación incompleta;
- consulta privada;
- certificado con resultado publicado;
- reportes por año y materia.
