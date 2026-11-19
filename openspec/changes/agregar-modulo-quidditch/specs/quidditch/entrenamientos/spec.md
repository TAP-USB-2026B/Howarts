## Purpose

Permitir al Capitán planificar sesiones de entrenamiento para su equipo, registrar la asistencia de los jugadores y hacer seguimiento de la participación a lo largo de la temporada.

## ADDED Requirements

### Requirement: Programación de entrenamientos por el Capitán
El sistema DEBE (MUST) permitir solo al Capitán programar sesiones de entrenamiento para su equipo con fecha futura, hora y lugar. (RF-QUI-06; HU-QUI-02.1)

#### Scenario: Entrenamiento programado exitosamente
- **WHEN** el Capitán de Hufflepuff programa un entrenamiento para el próximo martes a las 15:00 en el Campo de Quidditch
- **THEN** el entrenamiento aparece en el calendario del equipo y los jugadores pueden verlo

#### Scenario: Fecha pasada rechazada
- **WHEN** el Capitán intenta programar un entrenamiento con fecha de ayer
- **THEN** el sistema rechaza la operación e indica que la fecha debe ser futura

#### Scenario: Otro rol intenta programar entrenamiento
- **WHEN** un usuario que no es el Capitán intenta crear un entrenamiento
- **THEN** el sistema responde 403

### Requirement: Confirmación de asistencia por los jugadores
El sistema DEBE (MUST) permitir a cada jugador del equipo confirmar o declinar su asistencia a un entrenamiento programado hasta la hora de inicio. (RF-QUI-07; HU-QUI-02.2)

#### Scenario: Jugador confirma asistencia
- **WHEN** un jugador confirma su asistencia a un entrenamiento
- **THEN** su estado aparece como "Confirmado" en el resumen del Capitán

#### Scenario: Jugador declina asistencia
- **WHEN** un jugador declina su asistencia
- **THEN** su estado aparece como "No asiste" y el Capitán puede verlo

#### Scenario: Cambio de respuesta antes del inicio
- **WHEN** un jugador cambia su confirmación antes de la hora del entrenamiento
- **THEN** el nuevo estado queda registrado

### Requirement: Registro real de asistencia por el Capitán
El sistema DEBE (MUST) permitir al Capitán registrar la asistencia efectiva de cada jugador después de realizarse el entrenamiento. (RF-QUI-06; HU-QUI-02.3)

#### Scenario: Registro de asistencia
- **WHEN** el Capitán marca a un jugador como "asistió" tras el entrenamiento
- **THEN** queda registrado en el historial del jugador

#### Scenario: Entrenamiento cancelado
- **WHEN** el Capitán cancela un entrenamiento
- **THEN** el entrenamiento se marca como cancelado y no se puede registrar asistencia en él
