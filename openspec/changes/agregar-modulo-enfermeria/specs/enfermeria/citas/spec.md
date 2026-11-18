## Purpose

Permitir que los estudiantes pidan atención en la enfermería sin ir en persona y que el Enfermero organice su agenda diaria y semanal, con un ciclo de estados claro para cada cita.

## ADDED Requirements

### Requirement: Solicitud de cita por el estudiante
El sistema DEBE (MUST) permitir a un estudiante pedir una cita indicando el motivo y la fecha preferida. Toda cita nueva DEBE (MUST) quedar en estado "solicitada". (RF-ENF-04; HU-ENF-02.1)

#### Scenario: Cita válida
- **WHEN** un estudiante pide una cita con motivo "dolor de cabeza tras clase de Pociones" para mañana
- **THEN** el sistema registra la cita para ese estudiante en estado "solicitada"

#### Scenario: Motivo vacío
- **WHEN** un estudiante envía la solicitud sin motivo
- **THEN** el sistema rechaza la solicitud e indica que el motivo es obligatorio

### Requirement: Sin citas en fechas pasadas
El sistema NO DEBE (MUST NOT) aceptar citas, ni nuevas ni reprogramadas, en una fecha y hora anteriores al momento actual. (RF-ENF-04; EP-ENF-02)

#### Scenario: Fecha pasada al solicitar
- **WHEN** un estudiante pide una cita para ayer
- **THEN** el sistema rechaza la solicitud con un mensaje de fecha inválida y no crea la cita

#### Scenario: Fecha pasada al reprogramar
- **WHEN** el Enfermero reprograma una cita a una fecha anterior a hoy
- **THEN** el sistema rechaza el cambio y la cita conserva su fecha anterior

### Requirement: Ciclo de estados de la cita
El sistema DEBE (MUST) manejar los estados solicitada, confirmada, atendida y cancelada con estas transiciones: solicitada → confirmada, solicitada → cancelada, confirmada → atendida y confirmada → cancelada. Cualquier otra transición DEBE (MUST) rechazarse. (RF-ENF-06; EP-ENF-02)

#### Scenario: Solo una cita confirmada pasa a atendida
- **WHEN** el Enfermero intenta marcar como atendida una cita en estado "solicitada"
- **THEN** el sistema rechaza la transición y la cita sigue "solicitada"

#### Scenario: Una cita atendida o cancelada no cambia
- **WHEN** se intenta cambiar el estado de una cita "atendida" o "cancelada"
- **THEN** el sistema rechaza el cambio

### Requirement: Gestión de citas por el Enfermero
El sistema DEBE (MUST) permitir al Enfermero confirmar, reprogramar, cancelar o marcar como atendida una cita. Al marcarla como atendida el sistema DEBE (MUST) abrir el registro de atención ligado a esa cita. (RF-ENF-05; HU-ENF-02.4)

#### Scenario: Confirmar una cita
- **WHEN** el Enfermero confirma una cita "solicitada"
- **THEN** la cita pasa a "confirmada"

#### Scenario: Reprogramar una cita
- **WHEN** el Enfermero cambia la fecha de una cita "solicitada" o "confirmada" a una fecha futura
- **THEN** la cita queda con la nueva fecha y hora

#### Scenario: Atender una cita abre la atención
- **WHEN** el Enfermero marca como atendida una cita "confirmada"
- **THEN** la cita pasa a "atendida"
- **AND** el sistema abre el formulario de atención ya vinculado a esa cita y a ese estudiante

### Requirement: Cancelación por el estudiante
El sistema DEBE (MUST) permitir al estudiante cancelar sus propias citas que aún no han sido atendidas, y NO DEBE (MUST NOT) permitirle cancelar citas de otros estudiantes. (RF-ENF-05; HU-ENF-02.2)

#### Scenario: Cancelar una cita propia pendiente
- **WHEN** un estudiante cancela su cita en estado "solicitada" o "confirmada"
- **THEN** la cita pasa a "cancelada"

#### Scenario: Cancelar una cita ya atendida
- **WHEN** un estudiante intenta cancelar una cita "atendida"
- **THEN** el sistema rechaza la cancelación

#### Scenario: Cancelar la cita de otro
- **WHEN** un estudiante intenta cancelar una cita de otro estudiante
- **THEN** el sistema responde 403 (o 404) y la cita no cambia

### Requirement: Agenda del Enfermero
El sistema DEBE (MUST) mostrar al Enfermero la agenda del día y de la semana con las citas confirmadas y solicitadas, ordenadas por fecha y hora. (RF-ENF-05; HU-ENF-02.3)

#### Scenario: Agenda del día
- **WHEN** el Enfermero abre la agenda del día
- **THEN** ve las citas no canceladas de hoy ordenadas por hora, con estudiante, casa, motivo y estado

#### Scenario: Agenda semanal
- **WHEN** el Enfermero cambia a la vista semanal
- **THEN** ve las citas no canceladas de los próximos siete días agrupadas por día

### Requirement: Consulta de citas propias del estudiante
El sistema DEBE (MUST) mostrar al estudiante únicamente sus propias citas con su estado. (RF-ENF-04; HU-ENF-02.1)

#### Scenario: Listado de citas propias
- **WHEN** un estudiante abre "Mis citas"
- **THEN** ve solo sus citas con fecha, motivo y estado
