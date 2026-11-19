## Purpose

Permitir a cada casa de Hogwarts mantener un equipo de Quidditch con su plantilla de jugadores, sus posiciones y un Capitán responsable de la gestión deportiva interna.

## ADDED Requirements

### Requirement: Un equipo por casa
El sistema DEBE (MUST) mantener exactamente un equipo de Quidditch activo por cada casa (Gryffindor, Hufflepuff, Ravenclaw, Slytherin) por temporada. (RF-QUI-01; EP-QUI-01)

#### Scenario: Consulta del equipo de Gryffindor
- **WHEN** cualquier usuario autenticado abre la página del equipo de Gryffindor
- **THEN** el sistema muestra la plantilla activa con nombres, posiciones y el Capitán

#### Scenario: Intento de crear un segundo equipo para la misma casa
- **WHEN** se intenta crear un segundo equipo para Gryffindor en la misma temporada
- **THEN** el sistema rechaza la operación e indica que ya existe un equipo para esa casa

### Requirement: Inscripción de jugadores solo por casa
El sistema DEBE (MUST) permitir únicamente al Capitán inscribir estudiantes en su equipo, y solo si el estudiante pertenece a la misma casa del equipo. (RF-QUI-03, RF-QUI-04; RNF-QUI-01; HU-QUI-01.1)

#### Scenario: Inscripción exitosa
- **WHEN** el Capitán de Gryffindor inscribe a un estudiante de Gryffindor con posición disponible
- **THEN** el estudiante queda registrado como jugador activo del equipo

#### Scenario: Estudiante de otra casa rechazado
- **WHEN** el Capitán de Gryffindor intenta inscribir a un estudiante de Hufflepuff
- **THEN** el sistema rechaza la operación con un mensaje de error y el estudiante no se inscribe

#### Scenario: Cupo de posición agotado
- **WHEN** el Capitán intenta inscribir un cuarto Cazador cuando ya hay tres activos
- **THEN** el sistema rechaza la operación e indica que el cupo de esa posición está completo

### Requirement: Posiciones con límite máximo
El sistema DEBE (MUST) respetar los límites de posición por equipo: máximo 1 Buscador, 1 Guardián, 2 Golpeadores y 3 Cazadores activos simultáneamente. (RF-QUI-04; EP-QUI-01)

#### Scenario: Reasignación de posición
- **WHEN** el Capitán cambia la posición de un jugador a Guardián y ya hay un Guardián activo
- **THEN** el sistema pide confirmar el cambio (desplazando al Guardián actual) o cancela

### Requirement: Baja de jugador conservando historial
El sistema DEBE (MUST) permitir al Capitán dar de baja a un jugador del equipo activo sin borrar su historial de partidos ni sus estadísticas. (RF-QUI-03; HU-QUI-01.3)

#### Scenario: Baja de jugador
- **WHEN** el Capitán da de baja a un jugador
- **THEN** el jugador ya no aparece en la plantilla activa ni en convocatorias futuras
- **AND** sus estadísticas y registros de partidos anteriores se conservan

### Requirement: Capitán único y activo por equipo
El sistema DEBE (MUST) garantizar que haya exactamente un Capitán activo por equipo en todo momento. El Capitán DEBE (MUST) ser un jugador activo de la misma casa. (RF-QUI-02; HU-QUI-01.4)

#### Scenario: Equipo sin Capitán al crear
- **WHEN** se crea un equipo nuevo para una casa
- **THEN** el equipo existe sin Capitán hasta que el Jefe de Casa designe uno

### Requirement: Cambio de Capitán con confirmación del Jefe de Casa
El sistema DEBE (MUST) requerir la confirmación del Jefe de Casa cuando el Capitán proponga a otro jugador como nuevo Capitán. (RF-QUI-05; HU-QUI-01.4)

#### Scenario: Propuesta pendiente de confirmación
- **WHEN** el Capitán propone a otro jugador como nuevo Capitán
- **THEN** el cambio queda en estado pendiente y el Capitán actual conserva su rol

#### Scenario: Confirmación del Jefe de Casa
- **WHEN** el Jefe de Casa confirma la propuesta
- **THEN** el nuevo jugador queda como Capitán activo y el anterior pierde ese rol
