# Épicas e historias de usuario — ÉXTASIS

## Trazabilidad

Este backlog deriva de [`requerimentsEXT.md`](requerimentsEXT.md). Cada historia señala los requisitos que cubre; se mantienen sus prioridades `Must`, `Should` y `Could`.

## EP-EXT-01 — Convocatorias y configuración ÉXTASIS

**Objetivo:** administrar convocatorias avanzadas por año, materias y reglas académicas.

### HU-EXT-001 — Crear convocatoria ÉXTASIS

**Como** Director, Subdirector o personal académico autorizado, **quiero** crear una convocatoria ÉXTASIS, **para** organizar los exámenes de séptimo año.

**Requisitos:** REQ-EXT-F-001, REQ-EXT-F-003, REQ-EXT-S-002.

**Criterios de aceptación:**
- Se registran año, fechas de inscripción, fecha y modalidad del examen y publicación.
- La convocatoria se crea en `BORRADOR`.
- Solo personal autorizado puede crearla.

### HU-EXT-002 — Configurar materias y reglas de evaluación

**Como** administrador académico, **quiero** agregar materias, pesos, requisitos de elegibilidad y notas mínimas, **para** definir el proceso de evaluación de la convocatoria.

**Requisitos:** REQ-EXT-F-002, REQ-EXT-F-011.

**Criterios de aceptación:**
- Materias y reglas quedan guardadas como datos.
- Los pesos teórico/práctico suman 100%.
- Los requisitos de inscripción, aprobación y profesión se consultan desde servicios.

### HU-EXT-003 — Gestionar estados de convocatoria

**Como** personal académico autorizado, **quiero** abrir, cerrar, pasar a evaluación, publicar o anular una convocatoria, **para** controlar su ciclo de vida.

**Requisitos:** REQ-EXT-F-003, REQ-EXT-S-004.

**Criterios de aceptación:**
- Se respetan los estados definidos.
- Solo roles autorizados pueden cambiarlos.
- Los cambios posteriores a publicación no son silenciosos y quedan auditados.

## EP-EXT-02 — Elegibilidad e inscripción

**Objetivo:** inscribir estudiantes de séptimo año únicamente cuando cumplan los prerrequisitos de convocatoria, materia y TIMO.

### HU-EXT-004 — Inscribirse en una materia ÉXTASIS

**Como** estudiante elegible de séptimo año, **quiero** inscribirme en una materia de una convocatoria abierta, **para** presentar el examen.

**Requisitos:** REQ-EXT-F-004, REQ-EXT-D-001, REQ-EXT-D-003.

**Criterios de aceptación:**
- Se valida perfil activo, séptimo año, convocatoria, materia y período vigente.
- Se consulta la habilitación TIMO requerida mediante el servicio definido.
- Se validan requisitos adicionales y se rechazan duplicados.
- Cada rechazo explica de forma comprensible la regla incumplida.

### HU-EXT-005 — Registrar inscripción con asistencia administrativa

**Como** personal autorizado, **quiero** inscribir a un estudiante que cumple los requisitos, **para** atender casos administrativos permitidos.

**Requisitos:** REQ-EXT-F-004, REQ-EXT-F-005, REQ-EXT-S-003, REQ-EXT-S-004.

**Criterios de aceptación:**
- Se aplican las mismas reglas de elegibilidad que en la inscripción del estudiante.
- Se registra actor, fecha y motivo administrativo cuando aplique.
- Usuarios sin autorización no pueden inscribir a otra persona.

### HU-EXT-006 — Gestionar estados y listas de inscritos

**Como** profesor asignado o personal académico autorizado, **quiero** consultar y actualizar inscripciones, **para** preparar y controlar las sesiones de examen.

**Requisitos:** REQ-EXT-F-005, REQ-EXT-F-006, REQ-EXT-S-002, REQ-EXT-S-004.

**Criterios de aceptación:**
- El profesor solo ve inscritos de sus materias asignadas.
- Se pueden generar listados para tribunales y marcar presentado/no presentado según permisos.
- Cancelaciones con motivo y reasignaciones autorizadas quedan registradas.
- Se conserva el historial de la inscripción.

## EP-EXT-03 — Evaluación, resultados y publicación

**Objetivo:** registrar evaluaciones válidas, calcular aprobación y publicar de forma controlada.

### HU-EXT-007 — Registrar puntajes y observaciones

**Como** profesor asignado, **quiero** registrar los puntajes teórico/práctico y las observaciones, **para** documentar el resultado del estudiante.

**Requisitos:** REQ-EXT-F-007, REQ-EXT-S-002, REQ-EXT-S-003, REQ-EXT-S-004.

**Criterios de aceptación:**
- Solo puedo evaluar una materia que tengo asignada.
- Los puntajes son numéricos, están entre 0 y 100 y ambos se requieren para completar el resultado.
- Se guardan evaluador, fecha y estado de validación.
- Los pesos se obtienen de la configuración académica.

### HU-EXT-008 — Calcular calificación y aprobación

**Como** sistema, **quiero** calcular la nota oficial y el estado del resultado, **para** aplicar reglas uniformes y detectar aprobación o reprobación.

**Requisitos:** REQ-EXT-F-008.

**Criterios de aceptación:**
- Se aplica la escala oficial `S`, `EE`, `A`, `I`, `D`, `T` con límites incluidos.
- Se asigna `PENDIENTE`, `APROBADO`, `REPROBADO`, `NO_PRESENTADO` o `ANULADO` según datos y configuración.
- Puntajes inválidos o resultados incompletos se rechazan.
- Se prueba que los umbrales profesionales puedan ser superiores a la aprobación general.

### HU-EXT-009 — Revisar y publicar resultados

**Como** Director, Subdirector o superusuario, **quiero** validar y publicar resultados completos, **para** hacer oficiales las calificaciones ÉXTASIS.

**Requisitos:** REQ-EXT-F-009, REQ-EXT-S-004, REQ-EXT-S-005.

**Criterios de aceptación:**
- Profesor puede evaluar, pero no publicar.
- Solo los roles autorizados publican.
- No se publican resultados incompletos.
- La acción queda auditada y puede iniciar el cálculo de trayectorias.

### HU-EXT-010 — Ver resultado publicado

**Como** usuario autorizado según mi rol, **quiero** consultar un resultado publicado en modo de solo lectura, **para** conocer la nota y observaciones sin alterar el historial.

**Requisitos:** REQ-EXT-F-010, REQ-EXT-F-013, REQ-EXT-S-005, REQ-EXT-S-006.

**Criterios de aceptación:**
- La inscripción permanece en **Inscripciones registradas**.
- Después de publicar, la acción es `Ver` en lugar de `Evaluar`.
- Se muestran puntajes, nota, estado y observaciones con campos no editables.
- Las correcciones excepcionales requieren permiso, motivo, auditoría y conservación del valor anterior.

## EP-EXT-04 — Trayectorias profesionales

**Objetivo:** administrar requisitos por profesión y calcular recomendaciones basadas en resultados publicados.

### HU-EXT-011 — Configurar profesiones y requisitos

**Como** personal académico autorizado, **quiero** configurar profesiones, materias necesarias y notas mínimas, **para** mantener las reglas profesionales como datos.

**Requisitos:** REQ-EXT-F-011.

**Criterios de aceptación:**
- Cada trayectoria puede asociar materias necesarias y nota mínima por materia.
- Los cambios requieren autorización y quedan auditados.

### HU-EXT-012 — Consultar elegibilidad profesional

**Como** estudiante, **quiero** ver las trayectorias para las que cumplo requisitos, **para** conocer mis posibilidades académicas y profesionales.

**Requisitos:** REQ-EXT-F-012, REQ-EXT-F-013, REQ-EXT-S-006.

**Criterios de aceptación:**
- El cálculo usa resultados ÉXTASIS publicados.
- Muestra requisitos, materias aprobadas, pendientes y estado `elegible`, `pendiente` o `no elegible`.
- El estudiante solo ve sus propias trayectorias.
- Se aclara que la recomendación no garantiza admisión cuando existe una revisión externa.

## EP-EXT-05 — Historial, certificación y reportes

**Objetivo:** ofrecer historial individual, documentos oficiales e información académica agregada.

### HU-EXT-013 — Consultar historial académico propio

**Como** estudiante, **quiero** consultar mis inscripciones, resultados y certificaciones, **para** seguir mi progreso académico.

**Requisitos:** REQ-EXT-F-013, REQ-EXT-S-003, REQ-EXT-S-006.

**Criterios de aceptación:**
- Solo se muestran datos del estudiante autenticado.
- Resultados no publicados no aparecen como oficiales.
- Los resultados publicados son de solo lectura.

### HU-EXT-014 — Generar certificado o constancia

**Como** personal autorizado o estudiante según la política definida, **quiero** generar un certificado ÉXTASIS o constancia por materia, **para** acreditar un resultado publicado.

**Requisitos:** REQ-EXT-F-014, REQ-EXT-S-004.

**Prioridad:** Should.

**Criterios de aceptación:**
- El documento se basa en resultados publicados y se vincula al estudiante y al resultado.
- No puede alterar las calificaciones originales.
- Se registra quién y cuándo lo generó.

### HU-EXT-015 — Consultar reportes de convocatorias y rendimiento

**Como** Director, Subdirector o rol autorizado, **quiero** consultar reportes por año, materia y casa, **para** supervisar convocatorias y rendimiento.

**Requisitos:** REQ-EXT-F-015, REQ-EXT-S-002.

**Criterios de aceptación:**
- Se muestran inscritos, presentes, ausentes, aprobados y reprobados.
- Incluye distribución de notas, promedios, elegibilidad profesional y evolución histórica.
- Los reportes usan datos persistidos y respetan permisos globales o por casa.

## EP-EXT-06 — Seguridad, integración y calidad

**Objetivo:** proteger información académica, integrar los dominios requeridos y asegurar el comportamiento mediante pruebas.

### HU-EXT-016 — Reutilizar autenticación y permisos

**Como** administrador de seguridad, **quiero** que ÉXTASIS reutilice autenticación existente y aplique RBAC, **para** restringir cada operación y dato al rol autorizado.

**Requisitos:** REQ-EXT-S-001, REQ-EXT-S-002, REQ-EXT-S-003, REQ-EXT-S-006.

**Criterios de aceptación:**
- No se crea un login alternativo.
- Director/Subdirector administran y publican; profesores evalúan materias asignadas; Jefes de Casa consultan su casa; estudiantes consultan sus propios datos.
- La autorización se comprueba en vistas y servicios.

### HU-EXT-017 — Auditar cambios y conservar resultados publicados

**Como** administrador académico, **quiero** mantener trazabilidad de cambios y proteger resultados publicados, **para** preservar un historial confiable.

**Requisitos:** REQ-EXT-S-004, REQ-EXT-S-005.

**Criterios de aceptación:**
- Se registran actor, fecha/hora, acción, entidad, motivo y valores anteriores/nuevos según corresponda.
- No se modifica un resultado publicado por el flujo normal.
- Una excepción preserva el valor original y deja trazabilidad.

### HU-EXT-018 — Integrar TIMO y Gestión académica

**Como** sistema académico, **quiero** consultar las habilitaciones TIMO y reutilizar las entidades de estudiantes, profesores, cursos y materias, **para** validar ÉXTASIS sin duplicar reglas ni catálogos.

**Requisitos:** REQ-EXT-D-001, REQ-EXT-D-002, REQ-EXT-D-003, REQ-EXT-D-004.

**Criterios de aceptación:**
- La validación TIMO se invoca mediante un contrato explícito.
- Las asignaciones de profesor se comprueban con entidades de Gestión académica.
- Las inscripciones son únicas y los cambios de esquema tienen migraciones reproducibles.

### HU-EXT-019 — Verificar requisitos con pruebas automatizadas

**Como** equipo de desarrollo, **quiero** probar reglas académicas, permisos, privacidad, certificados y reportes, **para** prevenir regresiones y demostrar cumplimiento.

**Requisitos:** REQ-EXT-Q-001, REQ-EXT-Q-002, REQ-EXT-Q-003.

**Criterios de aceptación:**
- Hay pruebas de elegibilidad de séptimo año y TIMO, duplicados, escala, permisos, publicación, privacidad, inmutabilidad, trayectorias, certificados y reportes.
- Las reglas de dominio no viven en plantillas.
- La interfaz es responsive, accesible e integrada al dashboard.

## Orden sugerido de implementación

1. HU-EXT-018: integrar TIMO y Gestión académica.
2. HU-EXT-001 a HU-EXT-006: convocatorias, requisitos e inscripción.
3. HU-EXT-007 a HU-EXT-010: evaluación, publicación y consulta `Ver`.
4. HU-EXT-016 a HU-EXT-019: seguridad, auditoría y pruebas durante el desarrollo.
5. HU-EXT-011 y HU-EXT-012: trayectorias profesionales.
6. HU-EXT-013 y HU-EXT-015: historial y reportes.
7. HU-EXT-014: certificados y constancias.
