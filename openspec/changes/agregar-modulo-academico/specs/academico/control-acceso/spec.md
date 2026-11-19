## Purpose

Garantizar que nadie edite ni consulte información académica ajena: que el profesor administre solo los cursos que tiene asignados, que el estudiante lea solo sus propios registros, que la gestión del plan de estudios sea de la administración y que cada registro académico conserve su autor y sus fechas.

## ADDED Requirements

### Requirement: Acceso solo con sesión iniciada
El sistema DEBE (MUST) exigir sesión iniciada en todas las páginas del módulo académico; un visitante anónimo DEBE (MUST) ser redirigido al login. (§3 Roles y permisos)

#### Scenario: Visitante anónimo
- **WHEN** un usuario sin sesión abre cualquier página del módulo académico
- **THEN** el sistema lo redirige a la página de login

### Requirement: Gestión del plan de estudios restringida a la administración
El sistema DEBE (MUST) permitir crear y editar materias, cursos, asignación de docentes y bloques de horario únicamente al Director y al Subdirector. Ningún otro rol DEBE (MUST NOT) poder hacerlo. (RF-ACA-03, RF-ACA-05, RF-ACA-08; §3)

#### Scenario: Subdirector gestiona la oferta académica
- **WHEN** el Subdirector abre un curso y le asigna docente y horario
- **THEN** la operación se completa exitosamente

#### Scenario: Profesor intenta abrir un curso
- **WHEN** un usuario del grupo `profesor` intenta abrir un curso o cambiar un bloque de horario
- **THEN** el sistema responde 403

### Requirement: El profesor administra solo sus cursos
El sistema DEBE (MUST) permitir al profesor registrar asistencia, crear actividades, calificar y cerrar notas únicamente en los cursos de los que es docente responsable. En cualquier otro curso el sistema DEBE (MUST) responder 403. (RNF-ACA-01; RF-ACA-11, RF-ACA-14, RF-ACA-16, RF-ACA-18; §3)

#### Scenario: Profesor en su curso
- **WHEN** el docente responsable califica una actividad de su curso
- **THEN** la operación se completa exitosamente

#### Scenario: Profesor en un curso ajeno
- **WHEN** un profesor intenta calificar o registrar asistencia en un curso del que no es docente responsable
- **THEN** el sistema responde 403

#### Scenario: Lista de clase ajena
- **WHEN** un profesor solicita la lista de clase de un curso que no tiene asignado
- **THEN** el sistema responde 403

### Requirement: El estudiante accede solo a su propia información
El sistema DEBE (MUST) limitar al estudiante a sus propias materias, horario, calificaciones publicadas, asistencia e historial. El estudiante NO DEBE (MUST NOT) poder registrar asistencia, calificar, matricular a otros ni ver registros de terceros. (RNF-ACA-01; RF-ACA-19; §3)

#### Scenario: Estudiante consulta lo propio
- **WHEN** un estudiante abre "Mis materias", "Mi horario" o "Calificaciones"
- **THEN** ve únicamente los datos de sus propias matrículas

#### Scenario: Estudiante solicita datos de otro
- **WHEN** un estudiante solicita por identificador el boletín, la asistencia o el horario de otro estudiante
- **THEN** el sistema responde 403

#### Scenario: Prefecto con datos de terceros
- **WHEN** un usuario del grupo `prefecto` intenta consultar las calificaciones de otro estudiante
- **THEN** el sistema responde 403

### Requirement: Validación de pertenencia en el servidor
El sistema DEBE (MUST) validar en el servidor la pertenencia del curso al docente y del registro al estudiante, y NO DEBE (MUST NOT) depender de que la plantilla oculte las acciones no permitidas. (RNF-ACA-01)

#### Scenario: Petición POST directa
- **WHEN** un profesor envía directamente una petición POST para calificar en un curso ajeno, sin pasar por el formulario
- **THEN** el sistema rechaza la operación con 403 y no crea ni modifica ningún registro

### Requirement: Roles sin acceso al módulo académico
El sistema NO DEBE (MUST NOT) dar acceso a las páginas de gestión académica a los roles `bibliotecario`, `conserje` y `enfermero`. (§3 Roles y permisos)

#### Scenario: Bibliotecario intenta entrar
- **WHEN** un usuario del grupo `bibliotecario` abre una página de gestión académica
- **THEN** el sistema responde 403

### Requirement: Trazabilidad de los registros académicos
El sistema DEBE (MUST) guardar en cada calificación, cierre de nota final, registro de asistencia, corrección y promoción el usuario autor, la fecha de creación y la fecha de última modificación, asignadas automáticamente. (RNF-ACA-03)

#### Scenario: Registro de una calificación
- **WHEN** el docente guarda la calificación de un estudiante
- **THEN** el registro guarda al docente como autor y la fecha de creación sin que él las escriba

#### Scenario: Cierre de nota final
- **WHEN** el docente cierra la nota final de un curso
- **THEN** el sistema guarda el autor del cierre y su fecha
