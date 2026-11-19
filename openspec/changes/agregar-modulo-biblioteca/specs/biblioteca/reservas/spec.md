## Purpose

Permitir a los usuarios reservar un ejemplar que está prestado y recibir automáticamente el acceso cuando sea devuelto, siguiendo una cola FIFO.

## ADDED Requirements

### Requirement: Reservar un ejemplar no disponible
El sistema DEBE (MUST) permitir a cualquier usuario autenticado reservar un ejemplar que esté en estado "prestado". El sistema NO DEBE (MUST NOT) permitir reservar un ejemplar que ya esté disponible. (RF-BIB-04; HU-BIB-03.1)

#### Scenario: Reserva exitosa
- **WHEN** un estudiante reserva el ejemplar "HP-001" que está prestado
- **THEN** la reserva queda activa y el estudiante aparece en la cola de espera

#### Scenario: Intento de reservar un ejemplar disponible
- **WHEN** un estudiante intenta reservar un ejemplar con estado "disponible"
- **THEN** el sistema rechaza la reserva e indica que el ejemplar está disponible para préstamo directo

### Requirement: Activación automática de reserva al devolver
El sistema DEBE (MUST) activar automáticamente la reserva más antigua al devolver un ejemplar. El ejemplar DEBE (MUST) cambiar a estado "reservado" sin intervención manual del Bibliotecario. (HU-BIB-02.2)

#### Scenario: Activación de la primera reserva en la cola
- **WHEN** el Bibliotecario registra la devolución de un ejemplar con dos reservas activas
- **THEN** el ejemplar cambia a "reservado", la reserva más antigua queda como la activa a notificar y la segunda sigue en espera

### Requirement: Cancelar reserva propia
El sistema DEBE (MUST) permitir al usuario cancelar su propia reserva activa. (HU-BIB-03.2)

#### Scenario: Cancelación exitosa
- **WHEN** un estudiante cancela su reserva activa
- **THEN** la reserva queda inactiva y el siguiente en la cola (si existe) queda activo
