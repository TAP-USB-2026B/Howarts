# Issues de desarrollo — TIMO

Backlog derivado de [`requerimentsTIM.md`](requerimentsTIM.md) y [`epicasHistoriasUsuarioTIM.md`](epicasHistoriasUsuarioTIM.md). Los títulos se pueden copiar al tracker. Prioridades: `Must`, `Should`, `Could`.

## TIM-ISSUE-001 — Integrar entidades académicas para TIMO

**Tipo:** Dependencia / Backend  
**Prioridad:** Must  
**Épica:** EP-TIM-06  
**Historias:** HU-TIM-019  
**Requisitos:** REQ-TIM-D-001, REQ-TIM-D-002, REQ-TIM-D-003

### Descripción

Integrar TIMO con estudiantes, perfiles, casas, años, materias, cursos y asignaciones docentes existentes, evitando catálogos paralelos.

### Criterios de aceptación

- Convocatorias y materias referencian las entidades académicas correspondientes.
- Existe una asignación profesor–materia consultable por el backend.
- La inscripción es única por estudiante, convocatoria y materia.
- Las migraciones son reproducibles y no destruyen historial.

**Dependencias:** módulo Estudiantes y profesores; Gestión académica.

## TIM-ISSUE-002 — Crear modelos y migraciones de convocatoria TIMO

**Tipo:** Backend / Base de datos  
**Prioridad:** Must  
**Épica:** EP-TIM-01  
**Historias:** HU-TIM-001, HU-TIM-002, HU-TIM-003  
**Requisitos:** REQ-TIM-F-001, REQ-TIM-F-002, REQ-TIM-F-003

### Descripción

Persistir convocatorias, materias de convocatoria, fechas, estados, pesos, notas mínimas y requisitos previos.

### Criterios de aceptación

- La convocatoria registra año, apertura/cierre, fecha de examen y publicación.
- Estado inicial `BORRADOR`; se admiten los estados especificados.
- Los pesos por materia suman 100%.
- Materias y requisitos se almacenan como datos.
- Se aplican relaciones, restricciones e índices necesarios.

## TIM-ISSUE-003 — Administrar convocatorias desde la interfaz

**Tipo:** Backend / Interfaz  
**Prioridad:** Must  
**Épica:** EP-TIM-01  
**Historias:** HU-TIM-001, HU-TIM-002, HU-TIM-003  
**Requisitos:** REQ-TIM-F-001, REQ-TIM-F-002, REQ-TIM-F-003, REQ-TIM-S-002

### Descripción

Crear las pantallas y formularios para crear convocatoria, configurar materias y cambiar estados.

### Criterios de aceptación

- Director/Subdirector y administrador académico con permiso pueden operar.
- Los errores de fechas, pesos y datos requeridos se presentan claramente.
- La transición de estado se valida en backend.
- Cambios posteriores a publicación dejan auditoría.

## TIM-ISSUE-004 — Implementar inscripción y validación de elegibilidad

**Tipo:** Backend / Dominio  
**Prioridad:** Must  
**Épica:** EP-TIM-02  
**Historias:** HU-TIM-004, HU-TIM-005  
**Requisitos:** REQ-TIM-F-004, REQ-TIM-S-003, REQ-TIM-D-002

### Descripción

Implementar inscripción del estudiante y registro asistido por personal, usando una única regla de elegibilidad.

### Criterios de aceptación

- Valida perfil activo, quinto año, materia de convocatoria, estado abierto, fechas y prerrequisitos.
- Rechaza inscripción duplicada a nivel de servicio y persistencia.
- Devuelve motivos específicos y comprensibles.
- Registra actor y fecha en inscripciones asistidas.

## TIM-ISSUE-005 — Administrar estados de inscripción

**Tipo:** Backend / Interfaz  
**Prioridad:** Must  
**Épica:** EP-TIM-02  
**Historias:** HU-TIM-006  
**Requisitos:** REQ-TIM-F-005, REQ-TIM-S-004

### Descripción

Gestionar `INSCRITO`, `CANCELADO`, `PRESENTADO`, `NO_PRESENTADO` y `ANULADO` con autorización e historial.

### Criterios de aceptación

- Solo roles autorizados pueden cambiar el estado.
- Cancelación/anulación guarda motivo si corresponde.
- El registro no se borra del historial.
- Se registra responsable, fecha y estado anterior/nuevo.

## TIM-ISSUE-006 — Consultar inscritos por asignación docente

**Tipo:** Backend / Seguridad  
**Prioridad:** Must  
**Épica:** EP-TIM-03  
**Historias:** HU-TIM-007  
**Requisitos:** REQ-TIM-F-006, REQ-TIM-S-002, REQ-TIM-S-003

### Descripción

Mostrar al profesor las inscripciones de sus materias y bloquear cualquier acceso a materias no asignadas.

### Criterios de aceptación

- La asignación docente se comprueba en backend para lista y detalle.
- Un profesor no accede por URL directa a otra materia.
- No se confía en ocultar botones como único control.

## TIM-ISSUE-007 — Registrar evaluación y calcular nota TIMO

**Tipo:** Backend / Dominio / Testing  
**Prioridad:** Must  
**Épica:** EP-TIM-03  
**Historias:** HU-TIM-008, HU-TIM-009  
**Requisitos:** REQ-TIM-F-007, REQ-TIM-F-008, REQ-TIM-S-004, REQ-TIM-S-005

### Descripción

Registrar puntajes teórico/práctico, observaciones y evaluador; calcular puntaje ponderado, nota oficial y aprobación contra umbral configurable.

### Criterios de aceptación

- Los puntajes son obligatorios para completar y están entre 0 y 100.
- Se aplican los pesos configurados y se calcula `S/EE/A/I/D/T`.
- El umbral de aprobación/habilitación se consulta desde configuración.
- Se registran evaluador, fecha y auditoría.
- El flujo normal rechaza editar resultados publicados.
- La política de redondeo queda decidida y probada antes de cerrar el issue.

## TIM-ISSUE-008 — Revisar y publicar resultados

**Tipo:** Backend / Seguridad  
**Prioridad:** Must  
**Épica:** EP-TIM-03  
**Historias:** HU-TIM-010  
**Requisitos:** REQ-TIM-F-009, REQ-TIM-S-002, REQ-TIM-S-004, REQ-TIM-S-005

### Descripción

Implementar revisión y publicación oficial de resultados completos.

### Criterios de aceptación

- Solo Director, Subdirector o superusuario publica.
- Profesor puede evaluar, pero no publicar.
- Se rechazan resultados incompletos.
- Se auditan responsable, fecha y valores relevantes.
- Se define explícitamente si se publica por resultado o en lote y cómo queda registrada la revisión.

## TIM-ISSUE-009 — Consultar resultado publicado en modo Ver

**Tipo:** Interfaz / Seguridad  
**Prioridad:** Must  
**Épica:** EP-TIM-03  
**Historias:** HU-TIM-011  
**Requisitos:** REQ-TIM-F-010, REQ-TIM-F-013, REQ-TIM-S-003, REQ-TIM-S-005

### Descripción

Mantener la inscripción listada y reemplazar `Evaluar` por `Ver` al publicar el resultado.

### Criterios de aceptación

- La opción `Ver` solo aparece para resultado publicado.
- Muestra puntajes, nota, aprobación, estado y observaciones.
- Controles realmente de solo lectura y backend rechaza modificaciones.
- Correcciones excepcionales requieren permiso y auditoría.

## TIM-ISSUE-010 — Calcular y exponer habilitación avanzada

**Tipo:** Backend / Integración  
**Prioridad:** Must  
**Épica:** EP-TIM-04  
**Historias:** HU-TIM-012, HU-TIM-013  
**Requisitos:** REQ-TIM-F-011, REQ-TIM-F-012, REQ-TIM-D-001

### Descripción

Configurar la nota TIMO mínima por materia avanzada y exponer la elegibilidad a Gestión académica y ÉXTASIS.

### Criterios de aceptación

- Estados `HABILITADO`, `NO_HABILITADO`, `PENDIENTE`.
- El cálculo usa resultados publicados.
- Contrato de consulta estable y probado.
- No se duplica la regla en consumidores.

## TIM-ISSUE-011 — Historial privado del estudiante

**Tipo:** Interfaz / Seguridad  
**Prioridad:** Must  
**Épica:** EP-TIM-05  
**Historias:** HU-TIM-014  
**Requisitos:** REQ-TIM-F-013, REQ-TIM-S-003

### Criterios de aceptación

- Estudiante consulta solo sus propias inscripciones e historial.
- Resultados no publicados no se muestran como oficiales.
- Se valida propiedad en backend.

## TIM-ISSUE-012 — Reportes académicos TIMO

**Tipo:** Reportes  
**Prioridad:** Should  
**Épica:** EP-TIM-05  
**Historias:** HU-TIM-015  
**Requisitos:** REQ-TIM-F-014

### Criterios de aceptación

- Filtros por estudiante, curso, año, materia y casa según permisos.
- Incluye promedios, distribución de notas, ranking, habilitación y evolución histórica.
- Usa datos persistidos.
- Fórmulas y denominadores quedan documentados.

## TIM-ISSUE-013 — Certificado digital TIMO

**Tipo:** Feature  
**Prioridad:** Could  
**Épica:** EP-TIM-05  
**Historias:** HU-TIM-016  
**Requisitos:** REQ-TIM-F-015

### Criterios de aceptación

- Se genera solo desde resultado publicado.
- Se vincula al estudiante y resultado.
- No puede alterar la nota original.

## TIM-ISSUE-014 — Seguridad, auditoría y pruebas integrales TIMO

**Tipo:** Seguridad / Testing  
**Prioridad:** Must  
**Épica:** EP-TIM-06  
**Historias:** HU-TIM-017, HU-TIM-018, HU-TIM-020  
**Requisitos:** REQ-TIM-S-001 a REQ-TIM-S-005, REQ-TIM-Q-001 a REQ-TIM-Q-003

### Criterios de aceptación

- Reutiliza login/RBAC existente.
- Todas las operaciones validan permisos en servicio y vista.
- Auditoría registra actor, hora, acción, entidad y valores anterior/nuevo cuando aplique.
- Pruebas cubren elegibilidad, duplicados, escala, permisos, publicación, privacidad, habilitación e informes.
- Interfaz responsive/accesible y validaciones entendibles.
- Migraciones pueden aplicarse en una base limpia y sobre datos existentes.
