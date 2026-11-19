## Purpose

Representar el plan de siete años de Hogwarts en el sistema: mantener el historial académico de cada estudiante año por año, promoverlo al año siguiente al cerrar el periodo y permitir el seguimiento de su rendimiento, con los años cerrados como registro de solo lectura.

## ADDED Requirements

### Requirement: Historial académico por año cursado
El sistema DEBE (MUST) mantener, para cada estudiante y cada año del plan de siete años, las materias cursadas con su nota final, el promedio anual y el estado del año (en curso, aprobado o reprobado). (RF-ACA-20; RNF-ACA-04; HU-ACA-06.1)

#### Scenario: Consulta del historial propio
- **WHEN** un estudiante abre su historial académico
- **THEN** ve un bloque por año cursado con sus materias, la nota final de cada una y el estado del año

#### Scenario: Historial calculado desde los registros
- **WHEN** el docente cierra la nota final de una materia del periodo vigente
- **THEN** el historial del año en curso del estudiante refleja esa nota sin intervención manual

### Requirement: Años cerrados de solo lectura
El sistema NO DEBE (MUST NOT) permitir modificar las notas ni la asistencia de un periodo académico cerrado; tampoco DEBE (MUST NOT) borrar el historial de años anteriores. (RNF-ACA-05; HU-ACA-06.1)

#### Scenario: Edición en un periodo cerrado
- **WHEN** un docente intenta registrar o cambiar una calificación de un periodo cerrado
- **THEN** el sistema rechaza la operación e indica que el periodo está cerrado

#### Scenario: Cierre de periodo sin pérdida de datos
- **WHEN** el Director cierra el periodo académico
- **THEN** todos los registros del periodo se conservan y quedan en modo de consulta

### Requirement: Promoción al año siguiente
El sistema DEBE (MUST) permitir al Director y al Subdirector promover a un estudiante al año siguiente al cerrar el periodo, DEBE (MUST) advertir cuando tenga materias obligatorias no aprobadas y NO DEBE (MUST NOT) promover más allá del Séptimo Año. (RF-ACA-21; HU-ACA-06.2)

#### Scenario: Promoción normal
- **WHEN** el Director promueve a un estudiante de Tercer Año que aprobó todas sus obligatorias
- **THEN** el estudiante queda en Cuarto Año y la promoción se registra con autor y fecha

#### Scenario: Promoción con obligatorias no aprobadas
- **WHEN** el Director intenta promover a un estudiante con una obligatoria no aprobada
- **THEN** el sistema muestra la advertencia con las materias pendientes y exige confirmación explícita

#### Scenario: Estudiante de Séptimo Año
- **WHEN** el Director intenta promover a un estudiante de Séptimo Año
- **THEN** el sistema rechaza la operación e indica que ha completado el plan de siete años

#### Scenario: Rol sin permiso de promoción
- **WHEN** un profesor o un jefe de casa intenta promover a un estudiante
- **THEN** el sistema responde 403

> **Dependencia abierta — Estudiantes y profesores (DEP-ACA-01)**: la promoción escribe el año académico del estudiante, que es propiedad del módulo 2. Hasta su integración, la promoción opera solo sobre el historial académico de este módulo.

### Requirement: Seguimiento del rendimiento por casa
El sistema DEBE (MUST) permitir al Jefe de Casa consultar el rendimiento y la asistencia de los estudiantes de su casa, incluyendo las materias en riesgo (nota final I, D o T), y NO DEBE (MUST NOT) permitirle editar calificaciones ni asistencia desde esa vista. (RF-ACA-22; RNF-ACA-01; HU-ACA-06.3)

#### Scenario: Jefe de Casa consulta su casa
- **WHEN** el Jefe de Casa de Ravenclaw abre el seguimiento académico
- **THEN** ve a los estudiantes de Ravenclaw con su promedio, su asistencia y sus materias en riesgo

#### Scenario: Consulta de otra casa
- **WHEN** el Jefe de Casa de Ravenclaw solicita el seguimiento de un estudiante de Slytherin
- **THEN** el sistema responde 403

#### Scenario: Intento de edición desde el seguimiento
- **WHEN** el Jefe de Casa intenta modificar una calificación desde la vista de seguimiento
- **THEN** el sistema responde 403

> **Dependencia abierta — Estudiantes y profesores (DEP-ACA-03)**: la restricción a los estudiantes de su casa queda abierta hasta que el módulo 2 entregue la casa asignada a cada jefe de casa.

### Requirement: Consulta global para la administración
El sistema DEBE (MUST) permitir al Director y al Subdirector consultar el historial académico y la asistencia de cualquier estudiante del colegio. (RF-ACA-20, RF-ACA-22; §3 Roles y permisos)

#### Scenario: Director consulta un historial
- **WHEN** el Director abre el historial académico de cualquier estudiante
- **THEN** ve todos sus años cursados, sus notas finales y su asistencia

### Requirement: Historial expuesto para el módulo de exámenes
El sistema DEBE (MUST) exponer un único punto de consulta del historial de notas finales por estudiante y materia para que el módulo 4 valide el prerrequisito de nota mínima en materias avanzadas de Sexto y Séptimo Año. Esa consulta NO DEBE (MUST NOT) modificar ningún registro académico. (RF-ACA-23; HU-ACA-06.4)

#### Scenario: Consulta del prerrequisito
- **WHEN** el módulo de exámenes consulta la nota final de Transformaciones de un estudiante de Quinto Año
- **THEN** el sistema devuelve la nota en escala mágica y su estado de aprobación
- **AND** no se modifica ningún registro
