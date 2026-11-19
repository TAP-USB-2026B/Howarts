## Purpose

Gestionar el acceso a los materiales de la sección restringida de la biblioteca mediante un flujo formal de solicitud de autorización, revisión por autoridad académica y registro de préstamo con verificación.

## ADDED Requirements

### Requirement: Solicitar acceso a material restringido
El sistema DEBE (MUST) permitir a un estudiante o prefecto autenticado solicitar autorización para acceder a un material de la sección restringida, con justificación de texto obligatoria. (RF-BIB-08; HU-BIB-05.1)

#### Scenario: Solicitud exitosa
- **WHEN** un estudiante envía una solicitud de acceso al libro "Artes Oscuras Avanzadas" con justificación
- **THEN** se crea una `AutorizacionRestringida` en estado "pendiente" y el Profesor puede verla

#### Scenario: Solicitud sin justificación
- **WHEN** un estudiante intenta enviar la solicitud sin justificación
- **THEN** el sistema rechaza la operación con error de validación

### Requirement: Aprobar o rechazar solicitud (Profesor, Subdirector, Director)
El sistema DEBE (MUST) permitir a Profesores, Subdirectores y Directores revisar y resolver solicitudes de acceso a la sección restringida. (RF-BIB-08; HU-BIB-05.2)

#### Scenario: Profesor aprueba solicitud
- **WHEN** un Profesor aprueba la solicitud de un estudiante
- **THEN** la `AutorizacionRestringida` cambia a estado "aprobada" con la fecha de resolución y el nombre del aprobador

#### Scenario: Profesor rechaza solicitud
- **WHEN** un Profesor rechaza la solicitud con un comentario
- **THEN** la `AutorizacionRestringida` cambia a estado "rechazada"

#### Scenario: Rol no autorizado intenta resolver solicitud
- **WHEN** un usuario del grupo `estudiante` intenta aprobar una solicitud
- **THEN** el sistema responde 403

### Requirement: Préstamo de material restringido requiere autorización vigente
El sistema NO DEBE (MUST NOT) permitir al Bibliotecario registrar el préstamo de un material de la sección restringida sin que exista una `AutorizacionRestringida` aprobada y vigente para ese usuario y ese material. (RF-BIB-09; RNF-BIB-04)

#### Scenario: Préstamo con autorización vigente
- **WHEN** el Bibliotecario registra el préstamo de un material restringido con autorización aprobada
- **THEN** el préstamo se registra exitosamente y la autorización queda referenciada en el préstamo

#### Scenario: Préstamo sin autorización
- **WHEN** el Bibliotecario intenta registrar el préstamo de un material restringido sin autorización aprobada
- **THEN** el sistema rechaza la operación e indica que se requiere autorización
