## Purpose

Permitir que el docente responsable registre la asistencia de cada sesión de clase, que el sistema calcule el porcentaje acumulado de cada estudiante y que toda corrección posterior al plazo quede justificada y auditada.

## ADDED Requirements

### Requirement: Registro de asistencia por el docente del curso
El sistema DEBE (MUST) permitir registrar la asistencia de una sesión de clase únicamente al docente responsable de ese curso, al Director y al Subdirector. Cualquier otro usuario NO DEBE (MUST NOT) poder registrarla. (RF-ACA-11; RNF-ACA-01; HU-ACA-04.1)

#### Scenario: Profesor registra la asistencia de su curso
- **WHEN** el docente responsable marca la asistencia de la sesión del día de su curso
- **THEN** el sistema guarda un registro por cada estudiante con matrícula activa

#### Scenario: Profesor de otro curso
- **WHEN** un profesor intenta registrar la asistencia de un curso del que no es docente responsable
- **THEN** el sistema responde 403

#### Scenario: Estudiante intenta registrar asistencia
- **WHEN** un usuario del grupo `estudiante` intenta registrar la asistencia de una sesión
- **THEN** el sistema responde 403

### Requirement: Estados de asistencia
El sistema DEBE (MUST) aceptar exactamente los estados presente, ausente, tarde y excusado para cada estudiante en una sesión de clase. (RF-ACA-11; HU-ACA-04.1)

#### Scenario: Estado válido
- **WHEN** el docente marca a un estudiante como tarde
- **THEN** el registro queda guardado con ese estado

#### Scenario: Estado desconocido
- **WHEN** se envía un estado distinto de los cuatro definidos
- **THEN** el sistema rechaza la operación con un error de validación

### Requirement: Registro único por estudiante y sesión
El sistema NO DEBE (MUST NOT) guardar más de un registro de asistencia por la misma matrícula y la misma sesión de clase. (RF-ACA-11; RNF-ACA-04)

#### Scenario: Reenvío del formulario
- **WHEN** el docente guarda dos veces la lista de asistencia de la misma sesión
- **THEN** el sistema actualiza los registros existentes en lugar de duplicarlos

### Requirement: Guardado de la lista de clase en una sola operación
El sistema DEBE (MUST) guardar la asistencia de toda la lista de clase en una sola operación, sin ejecutar una consulta de escritura por estudiante. (RNF-ACA-09; HU-ACA-04.1)

#### Scenario: Lista de 40 estudiantes
- **WHEN** el docente guarda la asistencia de un curso con 40 estudiantes matriculados
- **THEN** el sistema persiste los 40 registros en una operación por lotes

### Requirement: Porcentaje de asistencia calculado desde los registros
El sistema DEBE (MUST) calcular el porcentaje de asistencia de cada estudiante por curso y periodo a partir de los registros persistidos, contando como asistencia los estados presente y excusado. (RF-ACA-12; RNF-ACA-04; HU-ACA-04.3)

#### Scenario: Cálculo del porcentaje
- **WHEN** un estudiante tiene 8 sesiones presentes, 1 excusada y 1 ausente de 10 sesiones
- **THEN** el sistema muestra un 90 % de asistencia en ese curso

#### Scenario: Curso sin sesiones registradas
- **WHEN** un curso todavía no tiene sesiones de clase registradas
- **THEN** el sistema muestra el porcentaje como no disponible, no como 0 %

### Requirement: Corrección de asistencia con plazo y justificación
El sistema DEBE (MUST) permitir corregir un registro de asistencia sin justificación dentro del plazo definido. Pasado el plazo, la corrección DEBE (MUST) exigir un motivo y DEBE (MUST) guardar el valor anterior, el nuevo valor, el autor y la fecha. (RF-ACA-13; RNF-ACA-03; HU-ACA-04.2)

#### Scenario: Corrección dentro del plazo
- **WHEN** el docente cambia un estado de ausente a presente dentro del plazo definido
- **THEN** el sistema guarda el cambio sin pedir motivo

#### Scenario: Corrección fuera del plazo
- **WHEN** el docente intenta cambiar un estado después del plazo definido
- **THEN** el sistema exige un motivo
- **AND** guarda una anotación con el valor anterior, el nuevo valor, el autor y la fecha

### Requirement: El estudiante consulta solo su propia asistencia
El sistema DEBE (MUST) permitir al estudiante consultar su asistencia por curso con el detalle de cada sesión, y NO DEBE (MUST NOT) mostrarle la asistencia de otros estudiantes. (RF-ACA-19; RNF-ACA-01; HU-ACA-04.3)

#### Scenario: Estudiante consulta su asistencia
- **WHEN** un estudiante abre su asistencia
- **THEN** ve su porcentaje por curso y el detalle de sus sesiones con el estado de cada una

#### Scenario: Estudiante intenta ver la asistencia de otro
- **WHEN** un estudiante solicita la asistencia de otro estudiante
- **THEN** el sistema responde 403
