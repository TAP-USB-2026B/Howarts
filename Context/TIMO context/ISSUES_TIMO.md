# Issues propuestos — Exámenes TIMO

> Convención: títulos `[exámenes] ...`

## Issue TIMO-001 — Modelo de datos y migraciones TIMO

**Tipo:** Feature  
**Prioridad:** Alta  
**Épica:** EP-TIMO-01  
**Etiquetas:** `backend`, `database`, `timo`, `migration`

### Descripción

Crear las entidades compartidas necesarias para representar convocatorias, materias, requisitos, inscripciones, resultados, habilitaciones y auditoría TIMO.

### Historias relacionadas

- HU-TIMO-001
- HU-TIMO-002
- HU-TIMO-009
- HU-TIMO-018

### Criterios

- existen migraciones reproducibles;
- hay unicidad de inscripción;
- existen índices para consultas frecuentes;
- se conserva auditoría y estado histórico.

---

## Issue TIMO-002 — Administración de convocatorias TIMO

**Tipo:** Feature  
**Prioridad:** Alta  
**Épica:** EP-TIMO-01  
**Etiquetas:** `feature`, `timo`, `rbac`, `frontend`

### Descripción

Permitir que personal autorizado cree y gestione convocatorias TIMO, materias, requisitos y estados.

### Historias relacionadas

- HU-TIMO-001
- HU-TIMO-002
- HU-TIMO-003

### Criterios

- solo usuarios autorizados pueden crear o modificar;
- fechas y materias son válidas;
- estados siguen el ciclo definido;
- cambios posteriores a publicación quedan auditados.

---

## Issue TIMO-003 — Inscripción elegible para TIMO

**Tipo:** Feature  
**Prioridad:** Alta  
**Épica:** EP-TIMO-02  
**Etiquetas:** `feature`, `timo`, `validation`

### Descripción

Implementar inscripción estudiantil y administrativa con todas las reglas de elegibilidad.

### Historias relacionadas

- HU-TIMO-004
- HU-TIMO-005
- HU-TIMO-006
- HU-TIMO-007

### Criterios

- quinto año obligatorio;
- convocatoria y materia válidas;
- período vigente;
- prerrequisitos válidos;
- duplicidad rechazada;
- errores específicos.

---

## Issue TIMO-004 — Registro y cálculo de resultados TIMO

**Tipo:** Feature  
**Prioridad:** Alta  
**Épica:** EP-TIMO-03  
**Etiquetas:** `feature`, `timo`, `calculation`, `tests`

### Descripción

Permitir registrar puntajes teóricos y prácticos y calcular la escala oficial.

### Historias relacionadas

- HU-TIMO-008
- HU-TIMO-009
- HU-TIMO-010
- HU-TIMO-011

### Criterios

- solo profesor asignado puede registrar;
- puntajes en `0–100`;
- pesos configurados por materia;
- clasificación `S/EE/A/I/D/T` centralizada;
- resultados incompletos no pueden publicarse.

---

## Issue TIMO-005 — Habilitación para materias avanzadas

**Tipo:** Feature  
**Prioridad:** Alta  
**Épica:** EP-TIMO-04  
**Etiquetas:** `feature`, `timo`, `domain`, `integration`

### Descripción

Configurar notas mínimas y calcular automáticamente la habilitación para nivel avanzado.

### Historias relacionadas

- HU-TIMO-012
- HU-TIMO-013

### Criterios

- requisitos configurados como datos;
- estados `HABILITADO`, `NO_HABILITADO` y `PENDIENTE`;
- habilitación calculada tras publicación;
- consulta disponible para ÉXTASIS.

---

## Issue TIMO-006 — Publicación y consulta privada de resultados

**Tipo:** Feature  
**Prioridad:** Alta  
**Épica:** EP-TIMO-05  
**Etiquetas:** `feature`, `timo`, `security`

### Descripción

Implementar revisión y publicación controlada, consulta propia del estudiante y historial básico.

### Historias relacionadas

- HU-TIMO-014
- HU-TIMO-015

### Criterios

- solo Director/Subdirector publica;
- publicación requiere resultados completos;
- estudiante solo consulta datos propios;
- publicación y modificaciones quedan auditadas.

---

## Issue TIMO-007 — Reportes académicos TIMO

**Tipo:** Feature  
**Prioridad:** Media  
**Épica:** EP-TIMO-05  
**Etiquetas:** `reports`, `timo`, `frontend`

### Descripción

Crear reportes por estudiante, materia, curso, año y casa usando datos persistidos.

### Historias relacionadas

- HU-TIMO-016

### Criterios

- promedios y distribución disponibles;
- ranking por casa disponible;
- habilitados identificables;
- evolución histórica disponible.

---

## Issue TIMO-008 — Certificados TIMO opcionales

**Tipo:** Feature  
**Prioridad:** Media  
**Épica:** EP-TIMO-05  
**Etiquetas:** `timo`, `certificate`, `optional`

### Descripción

Generar certificados digitales vinculados a resultados publicados.

### Historias relacionadas

- HU-TIMO-017

### Criterios

- solo resultados publicados;
- datos no editables manualmente;
- vínculo con historial académico.

---

## Issue TIMO-009 — Auditoría y RBAC TIMO

**Tipo:** Security  
**Prioridad:** Alta  
**Épica:** EP-TIMO-06  
**Etiquetas:** `security`, `rbac`, `audit`, `timo`

### Descripción

Aplicar permisos por rol y registrar altas, modificaciones y publicaciones.

### Historias relacionadas

- HU-TIMO-018
- HU-TIMO-019

### Criterios

- permisos diferenciados por rol;
- validaciones en vistas y servicios;
- responsable y fecha registrados;
- auditoría protegida.

---

## Issue TIMO-010 — Pruebas críticas TIMO

**Tipo:** Testing  
**Prioridad:** Alta  
**Épica:** EP-TIMO-01 a EP-TIMO-06  
**Etiquetas:** `tests`, `django`, `timo`, `quality`

### Descripción

Cubrir las reglas críticas, permisos y estados con pruebas Django.

### Criterios

- inscripción quinto año y rechazos;
- seis rangos de calificación;
- habilitación;
- profesor autorizado y no autorizado;
- consulta privada;
- publicación con auditoría;
- reportes persistidos.
