# Épicas e historias de usuario — Exámenes TIMO

## Product Backlog

### EP-TIMO-01 — Administración de convocatorias

**Objetivo:** permitir que personal autorizado configure y gestione convocatorias oficiales TIMO por año académico y asignatura.

#### HU-TIMO-001 — Crear convocatoria

**Como** Director, Subdirector o administrador académico, **quiero** crear una convocatoria TIMO, **para** habilitar oficialmente las evaluaciones de un año académico.

**Criterios de aceptación:**
- Permite registrar el año académico, fechas de inscripción, evaluación y publicación.
- La convocatoria se crea inicialmente en estado `BORRADOR`.
- Solo personal autorizado puede crearla.
- Los cambios quedan registrados en auditoría.

#### HU-TIMO-002 — Configurar materias y requisitos

**Como** administrador académico, **quiero** agregar materias y sus requisitos a una convocatoria, **para** definir qué puede evaluar y quién puede inscribirse.

**Criterios de aceptación:**
- Permite seleccionar las materias evaluadas.
- Permite configurar la nota mínima por materia.
- Permite configurar prerrequisitos académicos.
- Permite configurar los pesos teórico/práctico de cada materia.

#### HU-TIMO-003 — Gestionar estados de la convocatoria

**Como** personal autorizado, **quiero** activar, cerrar, anular o publicar una convocatoria, **para** controlar su ciclo de vida.

**Criterios de aceptación:**
- La convocatoria admite los estados `BORRADOR`, `ABIERTA`, `CERRADA`, `EN_EVALUACION`, `PUBLICADA` y `ANULADA`.
- Una convocatoria publicada no puede modificarse silenciosamente.
- Toda modificación posterior a publicación queda registrada con responsable y fecha.

---

### EP-TIMO-02 — Inscripción elegible de estudiantes

**Objetivo:** garantizar que únicamente estudiantes de quinto año que cumplan las reglas académicas puedan inscribirse.

#### HU-TIMO-004 — Inscribirse en una materia

**Como** estudiante, **quiero** inscribirme en una materia TIMO disponible, **para** presentar el examen correspondiente.

**Criterios de aceptación:**
- El usuario debe tener perfil de estudiante activo.
- El estudiante debe cursar quinto año.
- La materia debe pertenecer a una convocatoria activa.
- El período de inscripción debe estar vigente.
- No puede existir una inscripción repetida.
- Se deben validar los requisitos académicos previos.

#### HU-TIMO-005 — Inscribirse mediante personal autorizado

**Como** personal autorizado, **quiero** registrar la inscripción de un estudiante elegible, **para** atender casos administrativos válidos.

**Criterios de aceptación:**
- Se aplican las mismas reglas de elegibilidad que en la inscripción estudiantil.
- El registro puede añadirse únicamente con autorización explícita.
- Los rechazos muestran una explicación comprensible.

#### HU-TIMO-006 — Identificar el motivo del rechazo

**Como** estudiante o personal autorizado, **quiero** recibir el motivo específico de un rechazo, **para** conocer qué regla académica no se cumple.

**Criterios de aceptación:**
- Los mensajes identifican el requisito incumplido.
- Se informa si el estudiante no está en quinto año, la materia no está disponible, el período no está vigente, existe duplicidad o falta un rendimiento previo.

#### HU-TIMO-007 — Gestionar estados de inscripción

**Como** administración o profesor autorizado, **quiero** consultar y actualizar el estado de una inscripción, **para** reflejar si fue inscrito, cancelado, presentado, no presentado o anulado.

**Criterios de aceptación:**
- Se admiten los estados `INSCRITO`, `CANCELADO`, `PRESENTADO`, `NO_PRESENTADO` y `ANULADO`.
- La actualización requiere autorización.
- El cambio puede auditarse.

---

### EP-TIMO-03 — Evaluación y calificación

**Objetivo:** permitir el registro autorizado de pruebas teóricas y prácticas y calcular la calificación oficial.

#### HU-TIMO-008 — Consultar inscritos asignados

**Como** profesor, **quiero** consultar las inscripciones de las materias que tengo asignadas, **para** preparar y ejecutar las evaluaciones.

**Criterios de aceptación:**
- Solo se muestran materias asignadas al profesor.
- Un profesor no puede consultar materias no asignadas.
- La consulta respeta los permisos de Django y RBAC.

#### HU-TIMO-009 — Registrar puntajes

**Como** profesor autorizado, **quiero** registrar los puntajes teóricos y prácticos de mis estudiantes, **para** obtener el resultado final.

**Criterios de aceptación:**
- Permite registrar puntaje teórico, puntaje práctico y observaciones.
- Permite identificar al profesor evaluador y la fecha de registro.
- Los puntajes deben estar entre `0` y `100`.
- Los pesos se obtienen de la configuración de materia o convocatoria.

#### HU-TIMO-010 — Calcular la calificación oficial

**Como** sistema, **quiero** calcular automáticamente la nota final y convertirla a la escala oficial, **para** garantizar una calificación uniforme.

**Criterios de aceptación:**
- `S` corresponde a `95–100`.
- `EE` corresponde a `85–94`.
- `A` corresponde a `70–84`.
- `I` corresponde a `60–69`.
- `D` corresponde a `40–59`.
- `T` corresponde a `0–39`.
- La calificación se calcula en una capa de dominio o servicio, no en plantillas.

#### HU-TIMO-011 — Prevenir resultados inválidos

**Como** sistema, **quiero** rechazar puntajes incompletos o fuera de rango, **para** evitar resultados académicos incorrectos.

**Criterios de aceptación:**
- Se rechazan puntajes fuera de `0–100`.
- No se permite completar una publicación con calificaciones incompletas.
- Las modificaciones posteriores a publicación requieren autorización y auditoría.

---

### EP-TIMO-04 — Habilitación académica avanzada

**Objetivo:** determinar automáticamente qué materias pueden cursarse en nivel avanzado después de publicar los resultados.

#### HU-TIMO-012 — Configurar nota mínima para nivel avanzado

**Como** administrador académico, **quiero** definir la nota mínima TIMO que habilita una materia avanzada, **para** automatizar la elegibilidad académica.

**Criterios de aceptación:**
- La nota mínima se almacena como dato configurable.
- Puede aceptar escalas como `EE` o `A` según la materia.
- La regla no se duplica en vistas o plantillas.

#### HU-TIMO-013 — Calcular habilitación

**Como** sistema, **quiero** calcular la habilitación de una materia avanzada después de publicar el resultado, **para** informar al módulo académico y al estudiante.

**Criterios de aceptación:**
- Los estados posibles son `HABILITADO`, `NO_HABILITADO` y `PENDIENTE`.
- El resultado publicado y su calificación determinan la habilitación.
- La habilitación puede ser consultada por ÉXTASIS y por el módulo académico.

---

### EP-TIMO-05 — Publicación, consulta e historial

**Objetivo:** controlar la publicación de resultados y ofrecer consultas seguras e históricas.

#### HU-TIMO-014 — Revisar y publicar resultados

**Como** Director o Subdirector, **quiero** revisar y publicar los resultados TIMO, **para** hacer oficiales las calificaciones.

**Criterios de aceptación:**
- Solo personal autorizado puede publicar.
- Los resultados completos pasan por revisión antes de publicación.
- La publicación genera auditoría y actualización de estados.

#### HU-TIMO-015 — Consultar resultados propios

**Como** estudiante, **quiero** consultar únicamente mis inscripciones y resultados TIMO, **para** conocer mi rendimiento académico.

**Criterios de aceptación:**
- El estudiante solo puede ver sus propios datos.
- Se aplican controles además de ocultar enlaces en la interfaz.
- Los resultados muestran calificación y habilitación correspondiente.

#### HU-TIMO-016 — Consultar reportes académicos

**Como** Director, Subdirector o rol autorizado, **quiero** consultar reportes por estudiante, curso, año, materia y casa, **para** tomar decisiones académicas.

**Criterios de aceptación:**
- Incluye promedios, distribución de calificaciones y ranking por casa.
- Permite identificar estudiantes habilitados para materias avanzadas.
- Permite consultar evolución histórica.
- Los datos provienen de registros persistidos.

#### HU-TIMO-017 — Generar certificados digitales opcionales

**Como** administración autorizada, **quiero** generar un certificado digital vinculado a un resultado publicado, **para** documentar oficialmente la evaluación.

**Criterios de aceptación:**
- El certificado usa datos del resultado publicado.
- No permite modificar manualmente la calificación.
- Permite vincularse al historial académico del estudiante.

---

### EP-TIMO-06 — Auditoría, seguridad y trazabilidad

**Objetivo:** asegurar la trazabilidad y el control de accesos en todas las operaciones.

#### HU-TIMO-018 — Registrar cambios administrativos

**Como** administrador del sistema, **quiero** mantener un registro de altas, modificaciones y publicaciones, **para** auditar el módulo TIMO.

**Criterios de aceptación:**
- Se registra responsable, acción y fecha.
- Se registran cambios de estado y modificaciones posteriores a publicación.
- Los registros de auditoría no pueden ser alterados desde las vistas de usuario.

#### HU-TIMO-019 — Aplicar permisos por rol

**Como** administrador de seguridad, **quiero** aplicar permisos diferenciados por rol, **para** proteger operaciones académicas.

**Criterios de aceptación:**
- Director/Subdirector administra, publica y consulta globalmente.
- Profesor registra resultados solo de materias asignadas.
- Jefe de departamento consulta asignaturas bajo su responsabilidad.
- Estudiante consulta solo sus propios datos.
- Otros roles no tienen acceso administrativo salvo permiso explícito.

## Matriz de prioridad sugerida

| Prioridad | Historia | Justificación |
|---|---|---|
| Alta | HU-TIMO-001 a HU-TIMO-004 | Base funcional de convocatoria e inscripción |
| Alta | HU-TIMO-008 a HU-TIMO-011 | Evaluación y calificación oficial |
| Alta | HU-TIMO-012 a HU-TIMO-015 | Habilitación, publicación y consulta privada |
| Alta | HU-TIMO-018 y HU-TIMO-019 | Seguridad y trazabilidad obligatorias |
| Media | HU-TIMO-005 a HU-TIMO-007 | Operaciones administrativas adicionales |
| Media | HU-TIMO-016 y HU-TIMO-017 | Reportes y certificados incrementales |
