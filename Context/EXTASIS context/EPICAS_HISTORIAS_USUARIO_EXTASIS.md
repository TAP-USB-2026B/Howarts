# Épicas e historias de usuario — Exámenes ÉXTASIS

## Product Backlog

### EP-EXT-01 — Administración de convocatorias ÉXTASIS

**Objetivo:** permitir que personal autorizado configure convocatorias avanzadas por año académico y asignatura.

#### HU-EXT-001 — Crear convocatoria ÉXTASIS

**Como** Director, Subdirector o personal autorizado, **quiero** crear una convocatoria ÉXTASIS, **para** iniciar el proceso oficial de evaluaciones avanzadas.

**Criterios de aceptación:**
- Permite registrar el año académico y la asignatura.
- Permite definir apertura y cierre de inscripción.
- Permite definir fecha y modalidad del examen.
- Permite configurar la fecha de publicación.
- La convocatoria inicia en estado `BORRADOR`.

#### HU-EXT-002 — Configurar materias y requisitos

**Como** personal autorizado, **quiero** agregar materias y requisitos académicos a la convocatoria, **para** establecer quién puede inscribirse.

**Criterios de aceptación:**
- Permite seleccionar las materias evaluadas.
- Permite configurar requisitos TIMO previos.
- Permite configurar notas mínimas y requisitos adicionales por materia o carrera.
- Los pesos teórico/práctico se toman de la configuración central.

#### HU-EXT-003 — Gestionar el ciclo de vida

**Como** personal autorizado, **quiero** activar, cerrar, cancelar o publicar una convocatoria, **para** controlar su proceso.

**Criterios de aceptación:**
- Se admiten `BORRADOR`, `ABIERTA`, `CERRADA`, `EN_EVALUACION`, `PUBLICADA` y `ANULADA`.
- Una convocatoria publicada no puede modificarse silenciosamente.
- Toda modificación registra responsable y fecha.

---

### EP-EXT-02 — Elegibilidad e inscripción

**Objetivo:** validar que los estudiantes tengan derecho a inscribirse en ÉXTASIS y gestionar las inscripciones.

#### HU-EXT-004 — Inscribirse en ÉXTASIS

**Como** estudiante de séptimo año, **quiero** inscribirme en una materia disponible, **para** presentar su ÉXTASIS correspondiente.

**Criterios de aceptación:**
- El perfil debe estar activo.
- El estudiante debe cursar séptimo año.
- La materia debe pertenecer a la convocatoria.
- El período de inscripción debe estar vigente.
- Debe existir la habilitación TIMO requerida.
- No puede existir una inscripción duplicada.
- Se deben validar requisitos adicionales definidos por materia o carrera.

#### HU-EXT-005 — Explicar el rechazo de inscripción

**Como** estudiante o personal autorizado, **quiero** conocer la regla académica incumplida, **para** corregir o justificar la situación.

**Criterios de aceptación:**
- El mensaje identifica si falta séptimo año, TIMO requerido, nota mínima o si existe inscripción previa.
- Los motivos son comprensibles y no exponen información ajena.

#### HU-EXT-006 — Gestionar estados de inscripción

**Como** administración o profesor autorizado, **quiero** actualizar el estado de una inscripción, **para** registrar su progreso.

**Criterios de aceptación:**
- Se admiten `INSCRITO`, `CANCELADO`, `PRESENTADO`, `NO_PRESENTADO` y `ANULADO`.
- Cancelaciones y anulaciones requieren autorización y motivo.
- La operación queda registrada en auditoría.

#### HU-EXT-007 — Consultar y preparar inscritos

**Como** profesor, **quiero** consultar las inscripciones de mis materias asignadas, **para** preparar las sesiones de evaluación.

**Criterios de aceptación:**
- Solo se muestran materias asignadas al profesor.
- Permite generar listados para tribunales o jurados.
- Permite marcar presentado o no presentado según autorización.

#### HU-EXT-008 — Gestionar inscritos administrativamente

**Como** Director, Subdirector o personal autorizado, **quiero** revisar, cancelar o reasignar inscripciones, **para** resolver casos académicos.

**Criterios de aceptación:**
- Permite cancelar una inscripción con motivo.
- Permite revisar inscritos por materia, curso y año.
- Una reasignación solo se ejecuta mediante una operación autorizada.
- Los cambios quedan registrados en el historial.

---

### EP-EXT-03 — Evaluación y calificación

**Objetivo:** registrar resultados teórico/prácticos y aplicar la escala ÉXTASIS oficial.

#### HU-EXT-009 — Registrar puntajes del examen

**Como** profesor evaluador, **quiero** registrar puntajes teóricos y prácticos, **para** calcular el resultado final de ÉXTASIS.

**Criterios de aceptación:**
- Permite registrar prueba teórica, práctica, observaciones y profesor evaluador.
- Registra puntaje teórico, práctico y final.
- Los puntajes están entre `0` y `100`.
- La configuración de pesos proviene de materia o convocatoria.

#### HU-EXT-010 — Calcular la calificación oficial

**Como** sistema, **quiero** calcular la nota oficial ÉXTASIS, **para** determinar aprobación.

**Criterios de aceptación:**
- `S` corresponde a `95–100`.
- `EE` corresponde a `85–94`.
- `A` corresponde a `70–84`.
- `I` corresponde a `60–69`.
- `D` corresponde a `40–59`.
- `T` corresponde a `0–39`.
- El cálculo se centraliza en una capa de dominio o servicio.

#### HU-EXT-011 — Determinar estado de aprobación

**Como** sistema, **quiero** determinar el estado académico del resultado, **para** distinguir aprobación y situaciones especiales.

**Criterios de aceptación:**
- Los estados posibles son `PENDIENTE`, `APROBADO`, `REPROBADO`, `NO_PRESENTADO` y `ANULADO`.
- Solo existe aprobación si las puntuaciones son válidas y se alcanza la nota mínima configurada.
- `A`, `EE` y `S` son notas aprobatorias, sujeto a exigencias profesionales superiores.

#### HU-EXT-012 — Validar resultados antes de publicar

**Como** profesor o Director autorizado, **quiero** revisar resultados incompletos o pendientes, **para** evitar publicaciones inválidas.

**Criterios de aceptación:**
- No permite publicar resultados incompletos.
- Puede requerirse la revisión de un profesor antes de publicación.
- El estado de validación y el responsable quedan registrados.

---

### EP-EXT-04 — Evaluación de trayectorias profesionales

**Objetivo:** calcular la elegibilidad para carreras o profesiones según notas ÉXTASIS requeridas.

#### HU-EXT-013 — Configurar profesiones y requisitos

**Como** personal académico autorizado, **quiero** definir profesiones y materias mínimas, **para** evaluar trayectorias sin codificarlas en plantillas.

**Criterios de aceptación:**
- Las profesiones y requisitos se almacenan como datos.
- Cada profesión define materias necesarias y nota mínima por materia.
- Los datos pueden incluir requisitos especiales como Auror, Sanador o Profesor.

#### HU-EXT-014 — Consultar elegibilidad profesional

**Como** estudiante, **quiero** consultar las profesiones para las que soy elegible, **para** conocer posibles trayectorias académicas.

**Criterios de aceptación:**
- Cada trayectoria muestra materias necesarias y mínimas requeridas.
- Muestra materias aprobadas y pendientes.
- El estado global puede ser `elegible`, `pendiente` o `no elegible`.
- Una recomendación no implica una garantía automática si requiere revisión externa.

#### HU-EXT-015 — Actualizar elegibilidad después de publicación

**Como** sistema, **quiero** recalcular las trayectorias cuando se publiquen resultados válidos, **para** ofrecer recomendaciones actualizadas.

**Criterios de aceptación:**
- Solo se usan resultados publicados.
- Los resultados incompletos no generan elegibilidad.
- Cada cambio puede ser trazado al resultado académico utilizado.

---

### EP-EXT-05 — Publicación, certificados e historial

**Objetivo:** publicar resultados oficiales y generar documentos académicos vinculados e inmutables.

#### HU-EXT-016 — Publicar resultados ÉXTASIS

**Como** Director o Subdirector, **quiero** validar y publicar los resultados ÉXTASIS, **para** hacerlos oficiales.

**Criterios de aceptación:**
- Solo personal autorizado puede publicar.
- No permite publicar resultados incompletos.
- La publicación registra acción, responsable y fecha.
- Después de publicar se evalúan trayectorias profesionales.

#### HU-EXT-017 — Consultar el historial propio

**Como** estudiante, **quiero** consultar mis inscripciones, resultados y certificaciones, **para** conocer mi avance académico.

**Criterios de aceptación:**
- Solo devuelve datos del estudiante autenticado.
- Permite distinguir convocatoria, materia, resultado y estado.
- Los controles de acceso se aplican en el servicio además de la interfaz.

#### HU-EXT-018 — Generar certificado digital

**Como** administración autorizada, **quiero** generar un certificado digital ÉXTASIS, **para** documentar formalmente la formación avanzada.

**Criterios de aceptación:**
- El certificado usa exclusivamente datos de resultados publicados.
- Permite generar constancias por materia e historial académico.
- No permite modificar el resultado original después de generar el certificado.

---

### EP-EXT-06 — Reportes académicos

**Objetivo:** ofrecer información académica persistida y agregada para la toma de decisiones.

#### HU-EXT-019 — Consultar reportes de convocatorias

**Como** Director o rol autorizado, **quiero** consultar convocatorias por año, inscritos, presentes y ausentes, **para** supervisar el proceso ÉXTASIS.

**Criterios de aceptación:**
- Permite filtrar por año académico y materia.
- Muestra inscritos, presentes y ausentes.
- Los datos provienen de registros persistidos.

#### HU-EXT-020 — Consultar distribución y resultados

**Como** Director o rol autorizado, **quiero** consultar aprobados, reprobados y distribución `S, EE, A, I, D, T`, **para** analizar el rendimiento.

**Criterios de aceptación:**
- Permite promedios por materia y casa.
- Permite comparar convocatorias o años históricos.
- No presenta cifras temporales ficticias del dashboard.

#### HU-EXT-021 — Consultar elegibilidad profesional histórica

**Como** personal autorizado, **quiero** consultar elegibilidad profesional y estudiantes próximos a graduarse, **para** apoyar decisiones académicas.

**Criterios de aceptación:**
- Permite identificar trayectorias elegibles, pendientes y no elegibles.
- Permite consultar evolución histórica.
- Respeta los permisos de acceso global o por casa según el rol.

---

### EP-EXT-07 — Auditoría, seguridad y trazabilidad

**Objetivo:** garantizar controles de acceso y trazabilidad completa del módulo ÉXTASIS.

#### HU-EXT-022 — Auditar cambios y resultados

**Como** administrador académico, **quiero** mantener auditoría de cambios, resultados y estados, **para** asegurar trazabilidad completa.

**Criterios de aceptación:**
- Registra responsable, acción y fecha.
- Registra modificaciones posteriores a publicación.
- Mantiene el resultado original y su historial de cambios.

#### HU-EXT-023 — Aplicar permisos por rol

**Como** administrador de seguridad, **quiero** aplicar permisos diferenciados, **para** proteger la información y las operaciones.

**Criterios de aceptación:**
- Director/Subdirector administra convocatorias, publica y consulta reportes.
- Profesor consulta inscritos y registra resultados solo de materias asignadas.
- Jefe de Casa consulta estudiantes de su casa.
- Estudiante consulta solo sus propios datos.
- Otros roles no tienen acceso administrativo salvo permiso explícito.

## Matriz de prioridad sugerida

| Prioridad | Historia | Justificación |
|---|---|---|
| Alta | HU-EXT-001 a HU-EXT-006 | Convocatoria e inscripción elegible |
| Alta | HU-EXT-009 a HU-EXT-012 | Evaluación, calificación y publicación segura |
| Alta | HU-EXT-016 a HU-EXT-018 | Publicación oficial, historial y certificados |
| Alta | HU-EXT-022 y HU-EXT-023 | Seguridad y trazabilidad obligatorias |
| Media | HU-EXT-007 a HU-EXT-008 | Operación administrativa de inscritos |
| Media | HU-EXT-013 a HU-EXT-015 | Evaluación de trayectorias profesionales |
| Media | HU-EXT-019 a HU-EXT-021 | Reportes académicos e históricos |
