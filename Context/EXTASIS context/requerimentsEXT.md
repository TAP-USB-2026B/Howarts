# Requerimientos — Módulo de exámenes ÉXTASIS

## 1. Propósito y alcance

Este documento convierte el contexto ÉXTASIS en requisitos verificables. El módulo gestiona convocatorias avanzadas de séptimo año, inscripción condicionada por habilitación TIMO, evaluación, publicación, trayectorias profesionales, historial, certificados y reportes.

Debe reutilizar autenticación/RBAC, perfiles y entidades académicas existentes. No debe crear otro sistema de login.

### Prioridades

- **Must:** requerido para el flujo principal y cierre funcional.
- **Should:** necesario para consultas y operación académica completa, implementable incrementalmente.
- **Could:** opcional o futuro.

## 2. Requisitos funcionales

### Convocatorias

**REQ-EXT-F-001 — Crear convocatoria**  
**Prioridad:** Must  
Director, Subdirector o personal académico autorizado debe poder crear una convocatoria ÉXTASIS por año académico.

**Criterios de aceptación:**
- Registra año académico, apertura/cierre de inscripción, fecha y modalidad del examen y fecha de publicación.
- La convocatoria inicia en estado `BORRADOR`.
- Solo personal autorizado puede crearla.

**REQ-EXT-F-002 — Configurar materias y elegibilidad**  
**Prioridad:** Must  
La administración debe poder asociar materias y configurar requisitos de inscripción, habilitación TIMO, nota mínima de aprobación, requisitos profesionales y pesos teórico/práctico.

**Criterios de aceptación:**
- Las reglas se guardan como datos.
- La suma de pesos teórico/práctico es 100%.
- Los requisitos son consultables por servicios, sin duplicarlos en vistas o plantillas.

**REQ-EXT-F-003 — Gestionar estados de convocatoria**  
**Prioridad:** Must  
El sistema debe admitir `BORRADOR`, `ABIERTA`, `CERRADA`, `EN_EVALUACION`, `PUBLICADA` y `ANULADA`.

**Criterios de aceptación:**
- Solo roles autorizados cambian el estado.
- Una convocatoria publicada no puede modificarse silenciosamente.
- Los cambios posteriores quedan auditados.

### Inscripción y validación TIMO

**REQ-EXT-F-004 — Inscribir estudiante elegible**  
**Prioridad:** Must  
El sistema debe permitir la inscripción a una materia ÉXTASIS únicamente a un estudiante elegible de séptimo año.

**Criterios de aceptación:**
- El perfil está activo y el estudiante cursa séptimo año.
- La materia pertenece a una convocatoria abierta y el período está vigente.
- Existe la aprobación/habilitación TIMO requerida para esa materia, según la regla configurada.
- Se validan requisitos adicionales de materia o carrera.
- Se rechazan duplicados por estudiante, convocatoria y materia.
- Cada rechazo informa claramente la regla incumplida.

**REQ-EXT-F-005 — Gestionar estados de inscripción**  
**Prioridad:** Must  
El sistema debe administrar `INSCRITO`, `CANCELADO`, `PRESENTADO`, `NO_PRESENTADO` y `ANULADO`.

**Criterios de aceptación:**
- Las cancelaciones y anulaciones autorizadas requieren motivo.
- Los cambios quedan en el historial y no borran la inscripción original.

**REQ-EXT-F-006 — Gestionar inscritos**  
**Prioridad:** Must  
El profesor asignado debe poder revisar los inscritos de sus materias y preparar las sesiones de examen. La administración puede revisar, cancelar con motivo, reasignar mediante operación autorizada y generar listados para tribunales.

**Criterios de aceptación:**
- El profesor solo accede a las materias que tiene asignadas.
- Se puede marcar al estudiante como presentado o no presentado con autorización.
- La reasignación y cancelación quedan auditadas.

### Evaluación y publicación

**REQ-EXT-F-007 — Registrar evaluación**  
**Prioridad:** Must  
Un profesor asignado debe registrar puntajes teóricos y prácticos, observaciones, evaluador, fecha y estado de validación mientras el resultado no esté publicado.

**Criterios de aceptación:**
- Los puntajes son numéricos y están entre 0 y 100.
- Los dos componentes son necesarios para calcular el final.
- Los pesos se leen de la configuración académica.
- El profesor no puede evaluar materias que no tenga asignadas.

**REQ-EXT-F-008 — Calcular nota y aprobación**  
**Prioridad:** Must  
El sistema debe calcular la nota final con la escala compartida TIMO/ÉXTASIS y determinar `APROBADO`, `REPROBADO`, `PENDIENTE`, `NO_PRESENTADO` o `ANULADO` según puntuaciones y umbral configurado.

| Nota | Rango | Aprobatoria general |
|---|---:|---|
| S | 95–100 | Sí |
| EE | 85–94 | Sí |
| A | 70–84 | Sí |
| I | 60–69 | No |
| D | 40–59 | No |
| T | 0–39 | No |

**Criterios de aceptación:**
- Los límites de todos los rangos tienen pruebas automatizadas.
- Los resultados incompletos o puntajes fuera de rango se rechazan.
- Los requisitos profesionales pueden exigir notas superiores a la mínima general.

**REQ-EXT-F-009 — Revisar y publicar resultados**  
**Prioridad:** Must  
Solo Director, Subdirector o superusuario puede publicar un resultado completo y revisado.

**Criterios de aceptación:**
- Profesor puede evaluar, pero no publicar.
- No se permite publicar resultados incompletos.
- La publicación guarda responsable, fecha y estado.
- La publicación permite recalcular trayectorias y habilita la consulta oficial.

**REQ-EXT-F-010 — Ver resultado publicado**  
**Prioridad:** Must  
Después de evaluación, revisión y publicación, la inscripción debe permanecer en **Inscripciones registradas** y la acción disponible debe cambiar de `Evaluar` a `Ver`.

**Criterios de aceptación:**
- `Ver` solo aparece para resultados publicados.
- Muestra puntajes, nota, estado de aprobación/publicación y observaciones.
- Los campos son de solo lectura y no aceptan cambios.
- Una corrección excepcional requiere permiso explícito, motivo y auditoría completa.

### Trayectorias profesionales, historial y certificados

**REQ-EXT-F-011 — Configurar trayectorias profesionales**  
**Prioridad:** Must  
El personal autorizado debe definir profesiones, materias necesarias y nota mínima por materia como datos persistidos.

**REQ-EXT-F-012 — Calcular elegibilidad profesional**  
**Prioridad:** Must  
El sistema debe evaluar trayectorias usando únicamente resultados ÉXTASIS publicados.

**Criterios de aceptación:**
- Se muestran materias requeridas, aprobadas y pendientes.
- El estado global es `elegible`, `pendiente` o `no elegible`.
- Las recomendaciones no garantizan admisión a profesiones que requieran revisión externa.

**REQ-EXT-F-013 — Consultar historial propio**  
**Prioridad:** Must  
El estudiante debe consultar únicamente sus inscripciones, resultados, certificaciones y trayectorias.

**Criterios de aceptación:**
- Los resultados no publicados no se presentan como oficiales.
- La autorización se valida en backend.
- Los resultados publicados se consultan en modo solo lectura.

**REQ-EXT-F-014 — Generar certificados y constancias**  
**Prioridad:** Should  
El sistema debe generar certificados digitales ÉXTASIS, historial académico y constancias por materia a partir de resultados publicados.

**Criterios de aceptación:**
- Cada documento queda asociado al estudiante y al resultado publicado que lo sustenta.
- El documento no permite modificar el resultado original.
- Se registra quién y cuándo lo generó.

### Reportes

**REQ-EXT-F-015 — Consultar reportes académicos**  
**Prioridad:** Should  
Los roles autorizados deben consultar convocatorias, inscripciones, asistencia, resultados, distribución de notas y elegibilidad profesional.

**Criterios de aceptación:**
- Filtra por año y materia.
- Muestra inscritos, presentes, ausentes, aprobados y reprobados.
- Incluye distribución `S, EE, A, I, D, T`, promedios por materia/casa, evolución histórica y estudiantes próximos a graduarse.
- Usa datos persistidos y respeta el alcance de cada rol.

## 3. Requisitos de seguridad y trazabilidad

**REQ-EXT-S-001 — Reutilizar autenticación existente**  
El módulo debe usar el login, logout y grupos/permisos Django existentes.

**REQ-EXT-S-002 — Aplicar RBAC y alcance por casa/materia**  
Dirección administra convocatorias, valida y publica; profesor consulta/evalúa sus materias asignadas; Jefe de Casa consulta estudiantes de su casa; estudiante accede solo a sus datos.

**REQ-EXT-S-003 — Validar permisos en backend**  
Cada acción debe validar permisos en vistas y servicios. Ocultar un botón no es control de acceso suficiente.

**REQ-EXT-S-004 — Auditar acciones académicas**  
Registrar actor, acción, fecha/hora, entidad afectada, motivo cuando aplique y valores anteriores/nuevos en cambios de convocatorias, inscripciones, evaluaciones, estados, publicación, trayectorias y certificados.

**REQ-EXT-S-005 — Inmutabilidad posterior a publicación**  
Un resultado publicado no se puede alterar mediante el flujo normal. Toda excepción debe ser autorizada y auditable sin eliminar el valor histórico.

**REQ-EXT-S-006 — Privacidad**  
Estudiantes no pueden consultar resultados de otros estudiantes ni resultados no publicados como oficiales.

## 4. Requisitos de datos e integración

**REQ-EXT-D-001 — Integración TIMO**  
La elegibilidad debe consultarse mediante un contrato o servicio explícito de TIMO. No se deben duplicar reglas ni inferir habilitación mediante texto libre.

**REQ-EXT-D-002 — Integración académica**  
Estudiantes, año, cursos, materias y asignaciones docentes deben reutilizar las entidades de Gestión académica y Estudiantes/Profesores.

**REQ-EXT-D-003 — Persistencia consistente**  
Las inscripciones son únicas por estudiante, convocatoria y materia. Resultados y documentos se vinculan por identificadores persistentes.

**REQ-EXT-D-004 — Migraciones reproducibles**  
El esquema y los datos de configuración deben instalarse con migraciones reproducibles y sin pérdida inesperada.

## 5. Requisitos de calidad y pruebas

**REQ-EXT-Q-001 — Pruebas automatizadas**  
Cubrir elegibilidad de séptimo año y TIMO, duplicados, permisos por materia/casa, validación de puntajes, escala, aprobación, publicación completa, privacidad, inmutabilidad, trayectorias, certificados y reportes.

**REQ-EXT-Q-002 — Separación de responsabilidades**  
Reglas de elegibilidad, cálculo, aprobación y trayectorias residen en dominio/servicios; las plantillas solo presentan datos.

**REQ-EXT-Q-003 — Interfaz**  
La sección del dashboard distingue convocatorias, materias, inscritos, evaluación, publicación, historial, trayectorias y reportes. Debe ser responsive, accesible y mostrar mensajes claros de elegibilidad y rechazo.

## 6. Dependencias

- Módulo TIMO: notas publicadas y habilitaciones.
- Estudiantes y profesores: perfiles, año académico y asignaciones docentes.
- Gestión académica: materias, cursos, horarios y profesores asignados.
- Autenticación/RBAC, historial y dashboard existentes.

## 7. Fuera de alcance de la primera entrega

- Crear un sistema de autenticación nuevo.
- Microservicios o infraestructura distribuida.
- Garantizar automáticamente la admisión a una profesión que requiere revisión externa.
- Reportes avanzados o certificados si se priorizan para una iteración posterior; el flujo principal de examen, permisos, publicación y privacidad sí es obligatorio.
