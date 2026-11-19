# Épicas e historias de usuario — TIMO

## Trazabilidad

Este backlog deriva de [`requerimentsTIM.md`](requerimentsTIM.md). Cada historia identifica los requisitos que cubre; las prioridades `Must`, `Should` y `Could` se conservan para orientar la planificación.

## EP-TIM-01 — Convocatorias y configuración TIMO

**Objetivo:** administrar convocatorias anuales y reglas configurables para las materias evaluadas.

### HU-TIM-001 — Crear convocatoria

**Como** Director, Subdirector o administrador académico autorizado, **quiero** crear una convocatoria TIMO por año académico, **para** organizar la evaluación oficial de quinto año.

**Requisitos:** REQ-TIM-F-001, REQ-TIM-F-003, REQ-TIM-S-002.

**Criterios de aceptación:**
- Puedo registrar año académico, período de inscripción, fecha de examen y fecha de publicación.
- La convocatoria comienza en `BORRADOR`.
- Solo un rol autorizado puede crearla.

### HU-TIM-002 — Configurar materias y reglas de evaluación

**Como** administrador académico, **quiero** asociar materias, pesos, notas mínimas y requisitos previos a una convocatoria, **para** aplicar reglas correctas por materia.

**Requisitos:** REQ-TIM-F-002.

**Criterios de aceptación:**
- Cada materia de convocatoria tiene pesos teórico/práctico cuya suma es 100%.
- Puedo definir nota mínima y requisitos previos.
- La configuración se guarda como datos y se consume desde servicios.

### HU-TIM-003 — Gestionar el estado de la convocatoria

**Como** personal académico autorizado, **quiero** abrir, cerrar, pasar a evaluación, publicar o anular una convocatoria, **para** controlar su ciclo de vida.

**Requisitos:** REQ-TIM-F-003, REQ-TIM-S-004.

**Criterios de aceptación:**
- Se respetan los estados definidos por el módulo.
- Los cambios requieren autorización.
- Una convocatoria publicada no se altera silenciosamente; toda corrección registra responsable y fecha.

## EP-TIM-02 — Inscripción y estado del estudiante

**Objetivo:** permitir inscripciones válidas y mantener su estado durante todo el proceso.

### HU-TIM-004 — Inscribirse en una materia TIMO

**Como** estudiante elegible de quinto año, **quiero** solicitar inscripción en una materia de una convocatoria abierta, **para** presentar el examen.

**Requisitos:** REQ-TIM-F-004, REQ-TIM-D-002.

**Criterios de aceptación:**
- Se valida perfil activo, quinto año, convocatoria, materia, período y requisitos previos.
- Se rechaza una inscripción duplicada del mismo estudiante en la materia de esa convocatoria.
- El mensaje indica la regla incumplida.

### HU-TIM-005 — Registrar una inscripción por el estudiante

**Como** personal autorizado, **quiero** inscribir a un estudiante elegible, **para** atender el proceso administrativo cuando corresponda.

**Requisitos:** REQ-TIM-F-004, REQ-TIM-F-005, REQ-TIM-S-002, REQ-TIM-S-004.

**Criterios de aceptación:**
- Se aplican las mismas validaciones que en la inscripción del estudiante.
- La acción queda auditada con responsable y fecha.
- Los roles no autorizados no pueden inscribir en nombre de otra persona.

### HU-TIM-006 — Actualizar el estado de inscripción

**Como** personal académico autorizado, **quiero** marcar una inscripción como inscrita, cancelada, presentada, no presentada o anulada, **para** reflejar su situación real.

**Requisitos:** REQ-TIM-F-005, REQ-TIM-S-004.

**Criterios de aceptación:**
- Se admiten `INSCRITO`, `CANCELADO`, `PRESENTADO`, `NO_PRESENTADO` y `ANULADO`.
- Las cancelaciones y anulaciones registran motivo cuando corresponda.
- La inscripción histórica no se elimina.

## EP-TIM-03 — Evaluación, calificación y publicación

**Objetivo:** registrar resultados de forma autorizada, calcular la calificación oficial y publicarla bajo control.

### HU-TIM-007 — Consultar inscritos de materias asignadas

**Como** profesor, **quiero** consultar estudiantes inscritos únicamente en las materias que tengo asignadas, **para** preparar y realizar las evaluaciones.

**Requisitos:** REQ-TIM-F-006, REQ-TIM-S-002, REQ-TIM-S-003.

**Criterios de aceptación:**
- El sistema valida la asignación profesor–materia en el backend.
- No puedo consultar ni evaluar inscripciones de materias ajenas.
- El acceso no depende solo de ocultar enlaces.

### HU-TIM-008 — Registrar puntajes y observaciones

**Como** profesor asignado, **quiero** registrar puntajes teórico y práctico y observaciones, **para** documentar la evaluación del estudiante.

**Requisitos:** REQ-TIM-F-007, REQ-TIM-S-004, REQ-TIM-S-005.

**Criterios de aceptación:**
- Los puntajes deben estar entre 0 y 100 y ambos son necesarios para completar el resultado.
- Se registra evaluador y fecha.
- El sistema aplica los pesos configurados.
- No puedo modificar mediante el flujo normal un resultado publicado.

### HU-TIM-009 — Calcular nota y estado académico

**Como** estudiante y personal académico, **quiero** que el sistema calcule automáticamente la nota oficial y el estado, **para** evitar cálculos manuales inconsistentes.

**Requisitos:** REQ-TIM-F-008.

**Criterios de aceptación:**
- Se aplica la escala `S`, `EE`, `A`, `I`, `D`, `T` en sus rangos oficiales.
- La aprobación se determina contra la nota mínima configurada por materia.
- Se rechazan resultados incompletos y puntajes inválidos.
- Los límites de cada rango tienen pruebas.

### HU-TIM-010 — Revisar y publicar resultados

**Como** Director, Subdirector o superusuario, **quiero** revisar y publicar resultados completos, **para** hacer oficiales las calificaciones.

**Requisitos:** REQ-TIM-F-009, REQ-TIM-S-004, REQ-TIM-S-005.

**Criterios de aceptación:**
- Solo los roles autorizados pueden publicar.
- El profesor puede evaluar, pero no publicar.
- No se publica un resultado incompleto.
- Se registran actor, fecha y estado de publicación.

### HU-TIM-011 — Ver resultado publicado

**Como** usuario autorizado según mi rol, **quiero** consultar un resultado publicado en modo de solo lectura, **para** conocer la nota y sus observaciones sin alterar el registro.

**Requisitos:** REQ-TIM-F-010, REQ-TIM-F-013, REQ-TIM-S-005.

**Criterios de aceptación:**
- La inscripción permanece en el listado después de publicar.
- La acción cambia de `Evaluar` a `Ver` y solo aparece para resultados publicados.
- Se muestran puntajes, nota, estado y observaciones con campos no editables.
- Una corrección excepcional requiere autorización y auditoría.

## EP-TIM-04 — Habilitación para materias avanzadas

**Objetivo:** determinar y exponer la elegibilidad académica derivada de resultados TIMO publicados.

### HU-TIM-012 — Configurar nota mínima de habilitación

**Como** administrador académico, **quiero** definir la nota mínima TIMO requerida por una materia avanzada, **para** aplicar los prerrequisitos académicos acordados.

**Requisitos:** REQ-TIM-F-011, REQ-TIM-D-001.

**Criterios de aceptación:**
- La nota mínima se configura por materia como dato persistido.
- La regla se puede consultar desde el servicio de elegibilidad.

### HU-TIM-013 — Calcular y consultar habilitación

**Como** sistema académico, **quiero** calcular si cada estudiante está habilitado para una materia avanzada, **para** informar a Gestión académica y ÉXTASIS.

**Requisitos:** REQ-TIM-F-012, REQ-TIM-D-001.

**Criterios de aceptación:**
- La habilitación usa resultados publicados y devuelve `HABILITADO`, `NO_HABILITADO` o `PENDIENTE`.
- ÉXTASIS y Gestión académica consultan la regla mediante un contrato definido.
- La regla no está duplicada en vistas o plantillas.

## EP-TIM-05 — Historial, reportes y certificados

**Objetivo:** ofrecer consultas autorizadas basadas en datos persistidos y conservar constancias oficiales.

### HU-TIM-014 — Consultar historial propio

**Como** estudiante, **quiero** consultar mis propias inscripciones e historial TIMO, **para** conocer mis resultados y habilitaciones.

**Requisitos:** REQ-TIM-F-013, REQ-TIM-S-003.

**Criterios de aceptación:**
- Solo puedo consultar mis datos.
- Resultados no publicados no aparecen como oficiales.
- Las consultas se filtran en el backend.

### HU-TIM-015 — Consultar reportes académicos

**Como** Director, Subdirector o rol autorizado, **quiero** filtrar resultados por estudiante, curso, año, materia y casa, **para** analizar el rendimiento académico.

**Requisitos:** REQ-TIM-F-014.

**Criterios de aceptación:**
- Puedo consultar promedios, distribución de notas, ranking por casa, habilitación y evolución histórica.
- Los datos provienen de registros persistidos.
- Los permisos limitan el ámbito de los datos consultables.

### HU-TIM-016 — Generar certificado TIMO

**Como** personal académico autorizado, **quiero** emitir un certificado vinculado a un resultado publicado, **para** documentar la evaluación oficial.

**Requisitos:** REQ-TIM-F-015.

**Prioridad:** Could.

**Criterios de aceptación:**
- El certificado se basa en el resultado publicado.
- No permite modificar la calificación original.

## EP-TIM-06 — Seguridad, integración y calidad

**Objetivo:** proteger los datos, integrarse con los módulos académicos y verificar las reglas mediante pruebas.

### HU-TIM-017 — Reutilizar autenticación y aplicar permisos

**Como** administrador de seguridad, **quiero** que el módulo reutilice autenticación y permisos existentes, **para** mantener un único control de acceso coherente.

**Requisitos:** REQ-TIM-S-001, REQ-TIM-S-002, REQ-TIM-S-003.

**Criterios de aceptación:**
- No se crea un login alternativo.
- Vistas y servicios validan rol y propiedad de datos.
- Se respetan permisos de Dirección, Profesor, Jefe de departamento y Estudiante.

### HU-TIM-018 — Auditar cambios académicos

**Como** administrador académico, **quiero** consultar quién cambió qué y cuándo, **para** garantizar trazabilidad de inscripciones, evaluaciones y publicaciones.

**Requisitos:** REQ-TIM-S-004, REQ-TIM-S-005.

**Criterios de aceptación:**
- Se registra actor, acción, fecha/hora, objeto y detalles.
- Cuando haya modificación, se conservan valores anteriores y nuevos.
- Los registros no pueden alterarse mediante vistas de usuario.

### HU-TIM-019 — Integrar entidades académicas

**Como** equipo de desarrollo, **quiero** relacionar TIMO con estudiantes, profesores, cursos y materias existentes, **para** evitar catálogos y asignaciones duplicadas.

**Requisitos:** REQ-TIM-D-001, REQ-TIM-D-002, REQ-TIM-D-003.

**Criterios de aceptación:**
- Se reutilizan las entidades académicas existentes.
- La inscripción es única por estudiante, convocatoria y materia.
- Las migraciones son reproducibles y no eliminan datos inesperadamente.

### HU-TIM-020 — Verificar reglas críticas con pruebas

**Como** equipo de desarrollo, **quiero** automatizar pruebas de dominio, permisos, privacidad y persistencia, **para** evitar regresiones del proceso TIMO.

**Requisitos:** REQ-TIM-Q-001, REQ-TIM-Q-002, REQ-TIM-Q-003.

**Criterios de aceptación:**
- Hay pruebas para elegibilidad, duplicados, escala, habilitación, permisos, publicación, privacidad, auditoría y reportes.
- La lógica de dominio no reside en plantillas.
- La interfaz se integra al dashboard, es responsive y comunica los errores de forma comprensible.

## Orden sugerido de implementación

1. HU-TIM-019: integrar dependencias académicas.
2. HU-TIM-001 a HU-TIM-006: convocatoria e inscripción.
3. HU-TIM-007 a HU-TIM-011: evaluación y publicación.
4. HU-TIM-012 y HU-TIM-013: habilitación para nivel avanzado.
5. HU-TIM-017 a HU-TIM-020: seguridad, auditoría y pruebas continuas.
6. HU-TIM-014 y HU-TIM-015: historial y reportes.
7. HU-TIM-016: certificado opcional.
