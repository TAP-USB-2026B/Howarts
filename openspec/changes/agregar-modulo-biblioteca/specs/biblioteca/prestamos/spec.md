## Purpose

Gestionar el ciclo completo de préstamo y devolución de ejemplares, con control de disponibilidad en tiempo real y trazabilidad de cada operación.

## ADDED Requirements

### Requirement: Registrar préstamo (Bibliotecario)
El sistema DEBE (MUST) permitir solo al Bibliotecario registrar el préstamo de un ejemplar disponible a un usuario autenticado. El sistema NO DEBE (MUST NOT) permitir prestar un ejemplar que no esté en estado "disponible". (RF-BIB-02; RNF-BIB-01; RNF-BIB-02)

#### Scenario: Préstamo exitoso
- **WHEN** el Bibliotecario registra el préstamo del ejemplar "HP-001" al estudiante Harry Potter
- **THEN** el ejemplar cambia a estado "prestado" y aparece en el historial del estudiante con fecha de vencimiento

#### Scenario: Intento de prestar ejemplar ya prestado
- **WHEN** el Bibliotecario intenta prestar el ejemplar "HP-001" que ya está prestado
- **THEN** el sistema rechaza la operación con un error de disponibilidad

#### Scenario: Rol no-Bibliotecario intenta registrar préstamo
- **WHEN** un usuario del grupo `estudiante` intenta POST al endpoint de préstamo
- **THEN** el sistema responde 403

### Requirement: Registrar devolución (Bibliotecario)
El sistema DEBE (MUST) permitir al Bibliotecario registrar la devolución de un ejemplar prestado; al hacerlo, el ejemplar DEBE (MUST) actualizarse automáticamente según si tiene reservas activas o no. (RF-BIB-03; RNF-BIB-02)

#### Scenario: Devolución sin reservas activas
- **WHEN** el Bibliotecario registra la devolución de un ejemplar sin reservas activas
- **THEN** el ejemplar cambia a estado "disponible"

#### Scenario: Devolución con reserva activa
- **WHEN** el Bibliotecario registra la devolución de un ejemplar que tiene una reserva activa
- **THEN** el ejemplar cambia a estado "reservado" y se notifica al usuario de la reserva

### Requirement: Ver historial de préstamos (usuario)
El sistema DEBE (MUST) permitir a cualquier usuario autenticado ver su propio historial de préstamos. El Bibliotecario DEBE (MUST) poder ver el historial de cualquier usuario. (RF-BIB-06; HU-BIB-02.3)

#### Scenario: Estudiante consulta su historial
- **WHEN** un estudiante abre su historial de préstamos
- **THEN** ve sus préstamos activos (con fecha de vencimiento) y los devueltos (con fecha de devolución)

#### Scenario: Estudiante intenta ver historial de otro usuario
- **WHEN** un estudiante intenta acceder al historial de otro usuario
- **THEN** el sistema responde 403
