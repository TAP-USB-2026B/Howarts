## Purpose

Reunir en un solo lugar los datos de salud de cada estudiante de Hogwarts (tipo de sangre, alergias, condiciones crónicas y observaciones) para que la enfermería los tenga presentes en cada atención y el estudiante pueda consultarlos.

## ADDED Requirements

### Requirement: Historia médica única por estudiante
El sistema DEBE (MUST) mantener exactamente una historia médica por cada estudiante que tenga perfil de estudiante, con tipo de sangre, alergias, condiciones crónicas y observaciones. La historia DEBE (MUST) crearse vacía la primera vez que se abre si aún no existe. (RF-ENF-01; EP-ENF-01)

#### Scenario: Primera apertura crea la historia vacía
- **WHEN** el Enfermero abre la historia de un estudiante que nunca ha sido atendido
- **THEN** el sistema crea una historia médica vacía para ese estudiante y la muestra
- **AND** las aperturas siguientes muestran esa misma historia, sin crear otra

#### Scenario: Usuario sin perfil de estudiante
- **WHEN** se intenta abrir la historia médica de un usuario que no tiene perfil de estudiante
- **THEN** el sistema responde que no existe (404) y no crea ninguna historia

### Requirement: Búsqueda de estudiantes por nombre o casa
El sistema DEBE (MUST) permitir al Enfermero buscar estudiantes por nombre o por casa y abrir su historia médica desde el resultado. (RF-ENF-02; HU-ENF-01.1)

#### Scenario: Buscar por casa
- **WHEN** el Enfermero filtra la búsqueda por la casa "Hufflepuff"
- **THEN** el sistema lista solo estudiantes de Hufflepuff, cada uno con acceso a su historia médica

#### Scenario: Buscar por nombre
- **WHEN** el Enfermero escribe parte del nombre o usuario de un estudiante
- **THEN** el sistema lista los estudiantes que coinciden

### Requirement: Edición de la historia por el Enfermero
El sistema DEBE (MUST) permitir al Enfermero consultar y editar la historia médica de cualquier estudiante, incluidas alergias y condiciones crónicas. Ningún otro rol DEBE (MUST NOT) poder editarla. (RF-ENF-02; HU-ENF-01.2)

#### Scenario: Enfermero registra una alergia
- **WHEN** el Enfermero agrega "alergia al polen de mandrágora" a la historia de un estudiante y guarda
- **THEN** la alergia queda registrada en la historia del estudiante

#### Scenario: Otro rol intenta editar
- **WHEN** un usuario del grupo `director` o el propio estudiante envía una edición de la historia
- **THEN** el sistema rechaza la petición con 403 y la historia no cambia

### Requirement: Alergias resaltadas al atender
El sistema DEBE (MUST) mostrar resaltadas las alergias y condiciones crónicas del estudiante en el formulario de registro de una atención. (RF-ENF-01; HU-ENF-01.2)

#### Scenario: Estudiante con alergias registradas
- **WHEN** el Enfermero abre el registro de una atención para un estudiante con alergias registradas
- **THEN** las alergias aparecen destacadas visualmente antes de los campos de diagnóstico y tratamiento

### Requirement: Consulta de la propia historia por el estudiante
El sistema DEBE (MUST) permitir al estudiante ver su propia historia médica en modo solo lectura y NO DEBE (MUST NOT) permitirle ver la de otro estudiante. (RF-ENF-03; HU-ENF-01.3)

#### Scenario: Estudiante ve su historia
- **WHEN** un estudiante abre su historia médica
- **THEN** el sistema muestra sus datos de salud sin controles de edición

#### Scenario: Estudiante intenta abrir la historia de otro
- **WHEN** un estudiante solicita la historia médica de otro estudiante
- **THEN** el sistema responde con error 403 y no muestra ningún dato

### Requirement: Registro de cada acceso a la historia
El sistema DEBE (MUST) registrar cada vez que un usuario consulta o modifica una historia médica, guardando usuario, fecha y hora y tipo de acción (consulta o edición). (RF-ENF-17; EP-ENF-01)

#### Scenario: Consulta registrada
- **WHEN** cualquier usuario autorizado abre una historia médica
- **THEN** queda un registro de auditoría con ese usuario, la fecha y hora y la acción "consulta"

#### Scenario: Edición registrada
- **WHEN** el Enfermero guarda un cambio en una historia médica
- **THEN** queda un registro de auditoría con la acción "edición"

#### Scenario: Acceso denegado no expone datos
- **WHEN** un usuario sin permiso intenta abrir una historia y recibe 403
- **THEN** el sistema no muestra ningún dato clínico de esa historia
