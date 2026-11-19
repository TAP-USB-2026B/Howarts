# Issues de desarrollo — ÉXTASIS

Derivados de [`requerimentsEXT.md`](requerimentsEXT.md) y [`epicasHistoriasUsuarioEXT.md`](epicasHistoriasUsuarioEXT.md). Prioridades: `Must`, `Should`, `Could`.

## EXT-ISSUE-001 — Integrar TIMO y entidades académicas

**Tipo:** Dependencia / Backend  
**Prioridad:** Must  
**Épica:** EP-EXT-06  
**Historias:** HU-EXT-018  
**Requisitos:** REQ-EXT-D-001 a REQ-EXT-D-004

### Descripción

Conectar ÉXTASIS al servicio de habilitación TIMO y reutilizar perfiles, cursos, materias y asignaciones docentes existentes.

### Criterios de aceptación

- TIMO ofrece consulta de habilitación por estudiante, materia y resultado publicado.
- Existe mapeo explícito de cada materia ÉXTASIS a su requisito TIMO y nota mínima.
- Profesor–materia se valida desde Gestión académica.
- No se duplican catálogos ni reglas.
- Migraciones son reproducibles.

**Dependencias:** TIMO, Estudiantes/Profesores, Gestión académica.

## EXT-ISSUE-002 — Definir requisitos TIMO y reglas de redondeo

**Tipo:** Definición de negocio  
**Prioridad:** Must  
**Épica:** EP-EXT-01 / EP-EXT-02  
**Historias:** HU-EXT-002, HU-EXT-004, HU-EXT-008  
**Requisitos:** REQ-EXT-F-002, REQ-EXT-F-004, REQ-EXT-F-008

### Descripción

Acordar para cada materia ÉXTASIS el TIMO requerido, nota mínima y tratamiento de puntaje decimal antes de programar las reglas.

### Criterios de aceptación

- Existe tabla validada de correspondencias TIMO → ÉXTASIS.
- Cada regla identifica materia y umbral.
- Política de precisión/redondeo está aprobada y probada en los límites.
- Las reglas son datos configurables, no supuestos derivados del nombre.

## EXT-ISSUE-003 — Crear modelos y migraciones ÉXTASIS

**Tipo:** Backend / Base de datos  
**Prioridad:** Must  
**Épica:** EP-EXT-01, EP-EXT-02, EP-EXT-03, EP-EXT-04  
**Historias:** HU-EXT-001, HU-EXT-002, HU-EXT-004, HU-EXT-007, HU-EXT-011  
**Requisitos:** REQ-EXT-D-003, REQ-EXT-D-004

### Descripción

Persistir convocatoria, materias, requisitos, inscripciones, resultados, trayectorias profesionales, certificados y auditoría.

### Criterios de aceptación

- Inscripción única por estudiante, convocatoria y materia.
- Resultados/documentos se relacionan con estudiante y materia/convocatoria.
- Se aplican índices para consultas habituales.
- Migraciones reproducibles preservan historial.

## EXT-ISSUE-004 — Gestionar convocatorias y materias

**Tipo:** Backend / Interfaz  
**Prioridad:** Must  
**Épica:** EP-EXT-01  
**Historias:** HU-EXT-001, HU-EXT-002, HU-EXT-003  
**Requisitos:** REQ-EXT-F-001, REQ-EXT-F-002, REQ-EXT-F-003

### Criterios de aceptación

- Crear convocatoria con año, fechas, modalidad y estado `BORRADOR`.
- Configurar materias, pesos, nota mínima y reglas de elegibilidad.
- Pesos suman 100%.
- Estados se validan en backend.
- Edición posterior a publicación queda auditada.

## EXT-ISSUE-005 — Validar elegibilidad e inscribir estudiante

**Tipo:** Backend / Dominio / Testing  
**Prioridad:** Must  
**Épica:** EP-EXT-02  
**Historias:** HU-EXT-004, HU-EXT-005  
**Requisitos:** REQ-EXT-F-004, REQ-EXT-D-001, REQ-EXT-D-003

### Criterios de aceptación

- Valida perfil activo, séptimo año, materia, convocatoria y fecha.
- Consulta requisito TIMO mediante servicio y aplica mapeo configurado.
- Valida requisitos académicos adicionales.
- Rechaza duplicados por estudiante/convocatoria/materia.
- Explica la causa de rechazo sin revelar información de terceros.
- Inscripción asistida aplica las mismas reglas y registra actor.

## EXT-ISSUE-006 — Gestionar inscritos, asistencia y cancelaciones

**Tipo:** Backend / Interfaz  
**Prioridad:** Must  
**Épica:** EP-EXT-02  
**Historias:** HU-EXT-006  
**Requisitos:** REQ-EXT-F-005, REQ-EXT-F-006, REQ-EXT-S-004

### Criterios de aceptación

- Profesor consulta únicamente sus materias.
- Administración puede revisar inscritos, generar listados y reasignar mediante operación autorizada.
- Se registran presentación/no presentación.
- Cancelaciones guardan motivo.
- Cambios de estado/reasignación quedan auditados y la inscripción histórica se conserva.

## EXT-ISSUE-007 — Registrar resultados y calcular calificación

**Tipo:** Backend / Dominio / Testing  
**Prioridad:** Must  
**Épica:** EP-EXT-03  
**Historias:** HU-EXT-007, HU-EXT-008  
**Requisitos:** REQ-EXT-F-007, REQ-EXT-F-008

### Criterios de aceptación

- Profesor solo evalúa materia asignada.
- Puntajes teórico y práctico son obligatorios y están entre 0 y 100.
- Pesos y redondeo provienen de reglas acordadas.
- Se calcula nota `S/EE/A/I/D/T` y estado de aprobación.
- Umbrales de carrera pueden ser superiores a la aprobación general.
- Se guarda evaluador, fecha, observaciones y auditoría.

## EXT-ISSUE-008 — Revisar y publicar resultados

**Tipo:** Backend / Seguridad  
**Prioridad:** Must  
**Épica:** EP-EXT-03  
**Historias:** HU-EXT-009  
**Requisitos:** REQ-EXT-F-009, REQ-EXT-S-004, REQ-EXT-S-005

### Descripción

Implementar política aprobada de revisión y publicación individual o por convocatoria.

### Criterios de aceptación

- Publican Director, Subdirector o superusuario; profesor no publica.
- No se publican resultados incompletos/no revisados.
- Se audita responsable, fecha y resultado de publicación.
- Publicar habilita consultas oficiales y recálculo de trayectorias.

## EXT-ISSUE-009 — Mostrar Ver para resultados publicados

**Tipo:** Interfaz / Seguridad  
**Prioridad:** Must  
**Épica:** EP-EXT-03  
**Historias:** HU-EXT-010, HU-EXT-013  
**Requisitos:** REQ-EXT-F-010, REQ-EXT-F-013, REQ-EXT-S-005, REQ-EXT-S-006

### Criterios de aceptación

- La inscripción permanece en la lista.
- Acción cambia de `Evaluar` a `Ver` después de publicación.
- Puntajes, nota, estado y observaciones se muestran en solo lectura.
- Estudiante solo accede a sus datos; profesor a sus materias; Jefe de Casa a su casa.
- El backend impide edición por solicitudes directas.

## EXT-ISSUE-010 — Configurar y calcular trayectorias profesionales

**Tipo:** Backend / Dominio  
**Prioridad:** Must  
**Épica:** EP-EXT-04  
**Historias:** HU-EXT-011, HU-EXT-012  
**Requisitos:** REQ-EXT-F-011, REQ-EXT-F-012

### Criterios de aceptación

- Profesiones, materias necesarias y notas mínimas se configuran como datos.
- Elegibilidad usa resultados publicados únicamente.
- Se muestran materias aprobadas/pendientes y estados elegible, pendiente/no elegible.
- Recomendación no se presenta como admisión garantizada.

## EXT-ISSUE-011 — Historial privado ÉXTASIS

**Tipo:** Interfaz / Seguridad  
**Prioridad:** Must  
**Épica:** EP-EXT-05  
**Historias:** HU-EXT-013  
**Requisitos:** REQ-EXT-F-013, REQ-EXT-S-003, REQ-EXT-S-006

### Criterios de aceptación

- Estudiante consulta solo inscripciones, resultados y trayectorias propias.
- Resultados no publicados no aparecen como oficiales.
- El filtrado de propiedad se hace en backend.

## EXT-ISSUE-012 — Generar certificados y constancias

**Tipo:** Feature  
**Prioridad:** Should  
**Épica:** EP-EXT-05  
**Historias:** HU-EXT-014  
**Requisitos:** REQ-EXT-F-014

### Criterios de aceptación

- Genera documentos solo a partir de resultados publicados.
- Documento vinculado a estudiante y resultado fuente.
- Guarda emisor/fecha y no modifica nota original.
- Formato, autenticidad y política de reemisión acordados.

## EXT-ISSUE-013 — Reportes académicos ÉXTASIS

**Tipo:** Reportes  
**Prioridad:** Should  
**Épica:** EP-EXT-05  
**Historias:** HU-EXT-015  
**Requisitos:** REQ-EXT-F-015

### Criterios de aceptación

- Filtros por año y materia.
- Métricas de inscripción, presentes/ausentes, aprobados/reprobados, notas, promedios por materia/casa, evolución y elegibilidad.
- Datos persistidos y permisos globales/por casa.
- Fórmulas y criterio de graduación próxima documentados.

## EXT-ISSUE-014 — RBAC, privacidad, auditoría y pruebas integrales

**Tipo:** Seguridad / Testing  
**Prioridad:** Must  
**Épica:** EP-EXT-06  
**Historias:** HU-EXT-016, HU-EXT-017, HU-EXT-019  
**Requisitos:** REQ-EXT-S-001 a REQ-EXT-S-006, REQ-EXT-Q-001 a REQ-EXT-Q-003

### Criterios de aceptación

- Reutiliza autenticación y permisos existentes; valida acceso en vista y servicio.
- Jefe de Casa limitado a su casa; estudiante a sus datos; profesor a sus materias.
- Auditoría registra actor, fecha, acción, entidad, motivo y valores anterior/nuevo.
- Publicados son inmutables salvo excepción auditada.
- Pruebas cubren elegibilidad, permisos, privacidad, cálculo, publicación, trayectorias, certificados y reportes.
- Interfaz responsive, accesible e integrada al dashboard.
