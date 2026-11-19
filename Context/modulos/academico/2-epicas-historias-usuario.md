# Módulo 3 — Épicas e historias de usuario: Gestión académica

> Épicas e historias derivadas de `1-requerimientos.md`. Cada historia indica los requerimientos que cubre.

## EP-ACA-01 — Materias y plan de estudios

Como Director o Subdirector, quiero administrar el catálogo de materias del colegio para que el plan de estudios de los siete años refleje las asignaturas obligatorias y optativas de Hogwarts.

### HU-ACA-01.1 — Crear y editar una materia

**Como** Subdirector,
**quiero** registrar una materia con su nombre, tipo y los años en que se imparte,
**para que** pueda abrirse como curso en el periodo académico.

**Criterios de aceptación:** (RF-ACA-01, RF-ACA-03)
- Puedo marcar la materia como obligatoria u optativa.
- Las optativas no pueden tener un año de inicio menor a Tercer Año.
- Si el nombre ya existe, el sistema lo rechaza y no crea un duplicado.

### HU-ACA-01.2 — Desactivar una materia sin perder el historial

**Como** Subdirector,
**quiero** desactivar una materia que ya no se imparte,
**para** retirarla de la oferta sin borrar las notas de años anteriores.

**Criterios de aceptación:** (RF-ACA-03, RNF-ACA-05)
- Una materia con cursos históricos no se puede borrar, solo desactivar.
- La materia desactivada no aparece al crear cursos nuevos.
- Los historiales académicos que la contienen siguen mostrándola.

### HU-ACA-01.3 — Consultar el plan de siete años

**Como** estudiante,
**quiero** ver qué materias corresponden a cada año del plan,
**para** saber qué me espera y qué optativas podré elegir.

**Criterios de aceptación:** (RF-ACA-01, RF-ACA-02)
- Veo las siete obligatorias de Primer a Quinto Año.
- Veo las cinco optativas marcadas como disponibles desde Tercer Año.

---

## EP-ACA-02 — Cursos y asignación de docentes

Como Director o Subdirector, quiero abrir los cursos del periodo y asignarles docentes para que cada materia tenga un profesor responsable y una lista de estudiantes.

### HU-ACA-02.1 — Abrir un curso del periodo

**Como** Subdirector,
**quiero** abrir un curso con una materia, un año académico y un periodo,
**para** organizar la oferta académica del año escolar.

**Criterios de aceptación:** (RF-ACA-04)
- No puedo abrir dos cursos de la misma materia y año en el mismo periodo.
- Solo puedo usar materias activas y un periodo en estado abierto.
- El año académico solo acepta valores de 1 a 7.

### HU-ACA-02.2 — Asignar docente a un curso

**Como** Subdirector,
**quiero** asignar un profesor como responsable del curso,
**para que** sea quien registre asistencia y califique.

**Criterios de aceptación:** (RF-ACA-05)
- Solo puedo asignar usuarios del grupo `profesor`.
- El curso tiene un único docente responsable; reasignarlo deja registro del cambio.
- Al asignarlo, el curso aparece en "Mis cursos" del profesor.

### HU-ACA-02.3 — Matrícula automática en materias obligatorias

**Como** Subdirector,
**quiero** que los estudiantes de un año queden matriculados automáticamente en las obligatorias de ese año,
**para** no matricular uno por uno.

**Criterios de aceptación:** (RF-ACA-06, RF-ACA-07)
- Cada estudiante activo del año queda con una matrícula por curso obligatorio.
- Ejecutarlo dos veces no crea matrículas duplicadas.
- Un estudiante sin año académico asignado queda en un listado de pendientes.

### HU-ACA-02.4 — Elegir materias optativas

**Como** estudiante de Tercer Año o superior,
**quiero** elegir mis materias optativas,
**para** armar mi carga académica del periodo.

**Criterios de aceptación:** (RF-ACA-06, RF-ACA-07)
- Solo puedo elegir dentro del periodo de inscripción abierto.
- El sistema me impide superar el número máximo de optativas del periodo.
- No puedo inscribirme en una optativa cuyo cupo está lleno.
- Solo puedo inscribirme a mí mismo.

---

## EP-ACA-03 — Horarios de clase

Como estudiante o profesor, quiero consultar mi horario semanal para saber dónde y cuándo tengo clase.

### HU-ACA-03.1 — Definir el horario de un curso

**Como** Subdirector,
**quiero** asignar al curso sus bloques de clase con día, hora y aula,
**para** construir el horario del colegio.

**Criterios de aceptación:** (RF-ACA-08, RF-ACA-09)
- El sistema rechaza el bloque si el aula ya está ocupada en ese día y hora.
- El sistema rechaza el bloque si el docente ya tiene clase en ese día y hora.
- El sistema rechaza el bloque si los estudiantes de ese año ya tienen otra clase en ese día y hora.

### HU-ACA-03.2 — Consultar mi horario

**Como** estudiante,
**quiero** ver mi horario semanal con materia, hora, aula y profesor,
**para** organizar mi semana.

**Criterios de aceptación:** (RF-ACA-10, RNF-ACA-08)
- El horario muestra solo los cursos en los que estoy matriculado.
- Se ve correctamente en móvil, sin desplazamiento horizontal.

### HU-ACA-03.3 — Consultar el horario de mis cursos

**Como** profesor,
**quiero** ver el horario de los cursos que tengo asignados,
**para** saber mi carga semanal.

**Criterios de aceptación:** (RF-ACA-10)
- Solo veo los cursos de los que soy docente responsable.
- Desde cada bloque puedo entrar a la lista de clase del curso.

---

## EP-ACA-04 — Asistencia

Como profesor, quiero registrar la asistencia de mis clases para hacer seguimiento de la participación de cada estudiante.

### HU-ACA-04.1 — Registrar la asistencia de una sesión

**Como** profesor del curso,
**quiero** marcar la asistencia de cada estudiante en la sesión del día,
**para** dejar constancia de quién asistió.

**Criterios de aceptación:** (RF-ACA-11, RNF-ACA-01, RNF-ACA-09)
- Los estados disponibles son presente, ausente, tarde y excusado.
- Solo puedo registrar asistencia de cursos que tengo asignados; en otro curso recibo 403.
- La lista completa se guarda en una sola operación.

### HU-ACA-04.2 — Corregir un registro de asistencia

**Como** profesor del curso,
**quiero** corregir la asistencia de una sesión pasada,
**para** arreglar un error de registro.

**Criterios de aceptación:** (RF-ACA-13, RNF-ACA-03)
- Dentro del plazo definido corrijo libremente.
- Pasado el plazo, debo escribir un motivo y la corrección queda auditada con autor y fecha.
- El valor anterior se conserva en la anotación.

### HU-ACA-04.3 — Consultar mi asistencia

**Como** estudiante,
**quiero** ver mi asistencia por materia y mi porcentaje acumulado,
**para** saber cómo voy.

**Criterios de aceptación:** (RF-ACA-12, RF-ACA-19)
- Veo el porcentaje por curso y el detalle de sesiones con su estado.
- No veo la asistencia de mis compañeros.

---

## EP-ACA-05 — Calificaciones

Como profesor, quiero calificar a mis estudiantes en la escala mágica para que conozcan su desempeño y quede registrado en su historial.

### HU-ACA-05.1 — Crear actividades evaluativas

**Como** profesor del curso,
**quiero** crear actividades teóricas y prácticas con fecha y peso,
**para** definir cómo se califica el curso.

**Criterios de aceptación:** (RF-ACA-14, RF-ACA-15)
- El tipo es teórica o práctica.
- La suma de los pesos de las actividades del curso no puede exceder el 100 %.
- Si falta peso por asignar, el sistema me lo indica antes de cerrar la nota final.

### HU-ACA-05.2 — Registrar calificaciones

**Como** profesor del curso,
**quiero** registrar la nota de cada estudiante en una actividad,
**para** evaluar su desempeño.

**Criterios de aceptación:** (RF-ACA-16, RNF-ACA-02, RNF-ACA-09)
- Ingreso la nota de 0 a 100 y el sistema muestra su equivalente mágico (S, EE, A, I, D, T).
- Una nota fuera de 0–100 se rechaza.
- Puedo guardar las notas de toda la lista de clase en una sola operación.

### HU-ACA-05.3 — Publicar calificaciones

**Como** profesor del curso,
**quiero** publicar las calificaciones de una actividad,
**para que** los estudiantes las vean solo cuando estén listas.

**Criterios de aceptación:** (RF-ACA-19, RF-ACA-24)
- Mientras no publico, el estudiante no ve la nota.
- Al publicar, se dispara la notificación al estudiante (punto de integración con el módulo 10).

### HU-ACA-05.4 — Cerrar la nota final del curso

**Como** profesor del curso,
**quiero** cerrar la nota final calculada,
**para** dejar el resultado definitivo del periodo.

**Criterios de aceptación:** (RF-ACA-17, RF-ACA-18)
- La nota final es el promedio ponderado de las actividades, expresado en escala mágica.
- A o superior queda marcado como aprobado; I, D y T como no aprobado.
- Una vez cerrada no se edita: se corrige con una anotación con autor, fecha y motivo.

### HU-ACA-05.5 — Consultar mis calificaciones

**Como** estudiante,
**quiero** ver mis notas por actividad y mi nota final de cada materia,
**para** conocer mi rendimiento.

**Criterios de aceptación:** (RF-ACA-19, RNF-ACA-01)
- Solo veo mis propias calificaciones publicadas.
- Si intento abrir el boletín de otro estudiante, recibo 403.
- Veo la nota numérica y su equivalente en la escala mágica.

---

## EP-ACA-06 — Seguimiento académico y plan de siete años

Como Director, Jefe de Casa o estudiante, quiero seguir el avance académico a lo largo de los siete años para tomar decisiones a tiempo.

### HU-ACA-06.1 — Consultar el historial académico

**Como** estudiante,
**quiero** ver mi historial de los años cursados con sus materias y notas finales,
**para** tener la trayectoria completa.

**Criterios de aceptación:** (RF-ACA-20, RNF-ACA-05)
- Veo un bloque por año con las materias, su nota final y el estado del año.
- Los años cerrados son de solo lectura.

### HU-ACA-06.2 — Promover un estudiante al año siguiente

**Como** Director,
**quiero** promover a los estudiantes al cerrar el periodo,
**para** avanzar el plan de siete años.

**Criterios de aceptación:** (RF-ACA-21)
- El sistema me advierte si el estudiante tiene materias obligatorias no aprobadas.
- La promoción queda registrada en el historial con autor y fecha.
- No se puede promover más allá del Séptimo Año.

### HU-ACA-06.3 — Seguimiento del rendimiento de mi casa

**Como** Jefe de Casa,
**quiero** ver el rendimiento y la asistencia de los estudiantes de mi casa,
**para** apoyar a quienes van mal.

**Criterios de aceptación:** (RF-ACA-22, RNF-ACA-01)
- Solo veo estudiantes de mi casa.
- Veo promedio por estudiante y materias en riesgo (nota final I, D o T).
- No puedo editar calificaciones ni asistencia desde esta vista.

### HU-ACA-06.4 — Historial disponible para TIMO y ÉXTASIS

**Como** módulo de exámenes (módulo 4),
**quiero** consultar las notas finales de un estudiante,
**para** validar el prerrequisito de nota mínima en materias avanzadas de Sexto y Séptimo Año.

**Criterios de aceptación:** (RF-ACA-23)
- Existe un punto único de consulta del historial de notas finales por estudiante y materia.
- La consulta no modifica ningún registro académico.
