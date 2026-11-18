## Purpose

Dejar constancia de cada atención de la enfermería (lesiones, maldiciones, enfermedades, accidentes de Quidditch y otras), de las urgencias sin cita y de las hospitalizaciones con su ingreso y alta, con un historial clínico que no se pierde.

## ADDED Requirements

### Requirement: Registro de una atención
El sistema DEBE (MUST) permitir al Enfermero registrar una atención con fecha, tipo, síntomas, diagnóstico, tratamiento y notas, asociada a la historia médica del estudiante. El tipo DEBE (MUST) ser uno de: lesión, maldición, enfermedad, accidente de Quidditch u otro. (RF-ENF-07; HU-ENF-03.1)

#### Scenario: Atención completa
- **WHEN** el Enfermero registra una atención de tipo "maldición" con síntomas, diagnóstico y tratamiento
- **THEN** la atención queda en el historial clínico del estudiante con su autor y fecha

#### Scenario: Tipo no permitido
- **WHEN** se envía una atención con un tipo distinto de los cinco permitidos
- **THEN** el sistema rechaza el registro

### Requirement: Atención desde cita o como urgencia
El sistema DEBE (MUST) permitir que una atención provenga de una cita atendida o se registre directamente como urgencia, sin cita previa. Una cita DEBE (MUST) tener como máximo una atención asociada. (RF-ENF-08; HU-ENF-03.2)

#### Scenario: Urgencia sin cita
- **WHEN** el Enfermero registra una atención para un estudiante que llega herido de un partido, sin cita
- **THEN** la atención queda registrada sin cita asociada

#### Scenario: Atención desde cita
- **WHEN** el Enfermero completa la atención abierta al marcar una cita como atendida
- **THEN** la atención queda vinculada a esa cita

### Requirement: Historial clínico inmutable
El sistema NO DEBE (MUST NOT) permitir borrar una atención registrada desde la aplicación. Las correcciones DEBEN (MUST) hacerse como anotaciones nuevas con autor y fecha, que quedan en el historial junto a la atención original. (RNF-ENF-03; EP-ENF-03)

#### Scenario: Intento de borrar una atención
- **WHEN** cualquier usuario intenta eliminar una atención
- **THEN** el sistema no ofrece la acción y rechaza la petición directa
- **AND** la atención sigue en el historial

#### Scenario: Corrección mediante anotación
- **WHEN** el Enfermero corrige el diagnóstico de una atención pasada
- **THEN** el sistema guarda una anotación nueva con el texto de la corrección, su autor y fecha
- **AND** el contenido original de la atención se conserva visible

### Requirement: Hospitalización y alta
El sistema DEBE (MUST) permitir al Enfermero hospitalizar a un estudiante indicando cama, fecha de ingreso y motivo, opcionalmente ligada a una atención, y darle de alta. El alta DEBE (MUST) exigir fecha de alta y nota de salida, y la fecha de alta NO DEBE (MUST NOT) ser anterior a la de ingreso. (RF-ENF-09; HU-ENF-03.3)

#### Scenario: Ingreso
- **WHEN** el Enfermero hospitaliza a un estudiante en la cama 3 con motivo "petrificación"
- **THEN** el estudiante queda con una hospitalización abierta

#### Scenario: Alta sin nota
- **WHEN** el Enfermero intenta dar de alta sin fecha de alta o sin nota de salida
- **THEN** el sistema rechaza el alta y la hospitalización sigue abierta

#### Scenario: Alta válida
- **WHEN** el Enfermero da de alta con fecha y nota de salida
- **THEN** la hospitalización queda cerrada y el estudiante deja de figurar como hospitalizado

### Requirement: Una sola hospitalización abierta por estudiante
El sistema NO DEBE (MUST NOT) permitir que un estudiante tenga dos hospitalizaciones abiertas a la vez. (RF-ENF-09; EP-ENF-03)

#### Scenario: Segundo ingreso simultáneo
- **WHEN** el Enfermero intenta hospitalizar a un estudiante que ya tiene una hospitalización sin alta
- **THEN** el sistema rechaza el nuevo ingreso e indica la hospitalización abierta existente

### Requirement: Lista de hospitalizados actuales
El sistema DEBE (MUST) mostrar al Enfermero la lista de estudiantes hospitalizados en este momento, con cama, fecha de ingreso y motivo. (RF-ENF-10; HU-ENF-03.3)

#### Scenario: Consulta de hospitalizados
- **WHEN** el Enfermero abre la lista de hospitalizados
- **THEN** ve solo las hospitalizaciones sin alta, con estudiante, casa, cama, fecha de ingreso y motivo

### Requirement: Hospitalización visible para el jefe de casa sin motivo
El sistema DEBE (MUST) permitir al jefe de casa ver qué estudiantes de su casa están hospitalizados y desde cuándo, y NO DEBE (MUST NOT) mostrarle el motivo, el tipo de atención ni el diagnóstico. (RF-ENF-10; HU-ENF-03.4)
> **Dependencia abierta — Estudiantes y permisos** (módulo 2, rama `feature/estudiantes-profesores`): se necesita la casa asignada a cada usuario del grupo `jefe_casa` (DEP-ENF-01). El requisito queda abierto hasta que ese módulo lo entregue.

#### Scenario: Jefe de casa consulta su casa
- **WHEN** el jefe de casa de Gryffindor abre la lista de hospitalizados
- **THEN** ve solo estudiantes de Gryffindor con su fecha de ingreso
- **AND** no ve motivo, tipo ni diagnóstico

#### Scenario: Estudiante de otra casa
- **WHEN** un estudiante de Slytherin está hospitalizado
- **THEN** no aparece en la lista del jefe de casa de Gryffindor
